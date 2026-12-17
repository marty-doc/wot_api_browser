# gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog runtime API

- Module: gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:35Z
- Symbols: 172
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BG_IMAGE_RESOURCE_BY_TIER", 
    "BaseDialog", 
    "ButtonType", 
    "DateTimeFormatsEnum", 
    "Dict", 
    "IS_CHINA", 
    "ISystemMessages", 
    "IWotPlusController", 
    "List", 
    "MonoDialogTemplateViewModel", 
    "PERIODICITY_TO_RESOURCE", 
    "PRO_THRESHOLD_DAYS", 
    "R", 
    "SCH_CLIENT_MSG_TYPE", 
    "SOUNDS", 
    "SYS_MESSAGE_TYPE", 
    "SubscriptionAwardDialog", 
    "SubscriptionSettingsStorage", 
    "TYPE_CHECKING", 
    "WWISE", 
    "WotPlusInfoPageSource", 
    "WotPlusPeriodicityEnum", 
    "WotPlusTier", 
    "backport", 
    "dependency", 
    "getAvailableCoreBonuses", 
    "getDefaultBonusPacker", 
    "getRegionalDateTime", 
    "getUniqueAvailableProBonuses", 
    "json", 
    "showWotPlusInfoPage"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BACKGROUND_IMAGE", 
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_dumpContentParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._addButton

- Kind: method
- Signature: (self, monoButton)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "monoButton"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._buildButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "action", 
      "label", 
      "buttonType", 
      "isDisabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._dumpContentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._dumpResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CUSTOM", 
    "PRIMARY", 
    "SECONDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.DateTimeFormatsEnum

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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict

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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController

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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List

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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTION_CANCEL", 
    "ACTION_CLOSE", 
    "ACTION_CONFIRM", 
    "ACTION_ESCAPE", 
    "ACTION_SECONDARY", 
    "ACTION_SPACE", 
    "_initialize", 
    "getBackgroundImage", 
    "getButtons", 
    "getButtonsType", 
    "getContent", 
    "getContentType", 
    "getDimmerAlpha", 
    "getResources", 
    "getResourcesType", 
    "onAction", 
    "setBackgroundImage", 
    "setButtons", 
    "setContent", 
    "setDimmerAlpha", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getButtonsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getDimmerAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setButtons

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setContent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setDimmerAlpha

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.PRO_THRESHOLD_DAYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "INFO_PAGE_NAME", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VEHICLE_RENTAL_PAGE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_SubscriptionAwardDialog__buildBenefits", 
    "_SubscriptionAwardDialog__buildWotPlusCoreContent", 
    "_SubscriptionAwardDialog__buildWotPlusCoreResources", 
    "_SubscriptionAwardDialog__buildWotPlusProContent", 
    "_SubscriptionAwardDialog__buildWotPlusProResources", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_finalize", 
    "_onAction", 
    "_onInfo", 
    "_onLoading", 
    "_sendNotificationsOnClose", 
    "_setButtons", 
    "_systemMessages", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildBenefits

- Kind: method
- Signature: (self, benefitsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "benefitsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._buildContentParams

- Kind: method
- Signature: (self, unlockedTier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockedTier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._buildResourcesParams

- Kind: method
- Signature: (self, unlockedTier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockedTier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._sendNotificationsOnClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getCurrentTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getEnabledTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getFeatureAvailability

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getSpecificTierSettings

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAdditionalXPBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAdditionalXPBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAllProductCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBadgesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBestBattlePassBonusTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getCrewXPPerMinute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getDefCrewXPPerMinute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getEnabledBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExcludedMapsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehicleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getGoldReserveGain

- Kind: method
- Signature: (self, battleType, battleModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleType", 
      "battleModifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getMaxGoldReserveCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostBonusFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostCompatibleVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostCooldown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostExcludedTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProductCodesForTier

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getTierAvailableFeatures

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBadgesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBadgesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattleBonusesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattleBonusesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isCrewAssistantAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isCrewAssistantEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isEnabledForSteam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExclusiveVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExclusiveVehicleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isPassiveCrewXPAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isPassiveCrewXPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProBoostFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProBoostFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProductEnabledForSteam

- Kind: method
- Signature: (self, tier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isVehicleProBoostCompatible

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.iterTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.reverseIterTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.updateTierID

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/settings_helpers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusInfoPageSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GOLD_RESERVES", 
    "REWARD_SCREEN", 
    "SHOP", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusPeriodicityEnum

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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusTier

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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.getAvailableCoreBonuses

- Kind: function
- Signature: (storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "storage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.getDefaultBonusPacker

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.getRegionalDateTime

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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.getUniqueAvailableProBonuses

- Kind: function
- Signature: (storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "storage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.showWotPlusInfoPage

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._addButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._buildButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._dumpContentParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._dumpResourcesParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._onAction (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.DateTimeFormatsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.destroy (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.proto (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getButtonsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getResourcesType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildBenefits (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._buildContentParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onAction (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._sendNotificationsOnClose (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog — INHERITS → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getCurrentTierSettings (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getEnabledTierSettings (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getFeatureAvailability (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getSpecificTierSettings (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAdditionalXPBonusConfig (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAdditionalXPBonusCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAllProductCodes (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBadgesConfig (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBestBattlePassBonusTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getCrewXPPerMinute (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getDefCrewXPPerMinute (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getEnabledBadges (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExcludedMapsCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehicleConfig (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getGoldReserveGain (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getMaxGoldReserveCapacity (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostBonusFactors (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostCompatibleVehicles (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostCooldown (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostExcludedTags (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProductCodesForTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getTierAvailableFeatures (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBadgesAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBadgesEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattleBonusesAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattleBonusesEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isCrewAssistantAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isCrewAssistantEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isEnabledForSteam (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExclusiveVehicleAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExclusiveVehicleEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isPassiveCrewXPAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isPassiveCrewXPEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProBoostFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProBoostFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProductEnabledForSteam (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isVehicleProBoostCompatible (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.iterTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.reverseIterTiers (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.updateTierID (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusInfoPageSource — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusPeriodicityEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog — IMPORTS → WWISE (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:35Z | runtime_introspection | Read-only REPL inventory: 172 symbols and 169 relationships.
