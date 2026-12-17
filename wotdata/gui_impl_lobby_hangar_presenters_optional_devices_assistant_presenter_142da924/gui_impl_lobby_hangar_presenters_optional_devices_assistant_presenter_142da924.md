# gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:16Z
- Symbols: 125
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseStateObserver", 
    "Event", 
    "IGlobalListener", 
    "IWotPlusController", 
    "OptionalDevicesAssistantModel", 
    "OptionalDevicesAssistantPresenter", 
    "OptionalDevicesAssistantView", 
    "PopularLoadoutsTooltip", 
    "QUEUE_TYPE", 
    "R", 
    "ViewComponent", 
    "_OptionalDevicesObserver", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "typing", 
    "visitor"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController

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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController", 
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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getOptionalDevicesAssistantPresets", 
    "getOptionalDevicesAssistantPresetsType", 
    "getSelectedPresetType", 
    "getState", 
    "onPresetSelected", 
    "selectedPreset", 
    "setOptionalDevicesAssistantPresets", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresetsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getSelectedPresetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.selectedPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.setOptionalDevicesAssistantPresets

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptionalDevicesAssistantPresenter__onConfigModelUpdated", 
    "_OptionalDevicesAssistantPresenter__onEquipEntered", 
    "_OptionalDevicesAssistantPresenter__onVehicleChanged", 
    "_OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance", 
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_getEvents", 
    "_removeOptionalDevicesAssistantPanel", 
    "_wotPlusController", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance

- Kind: method
- Signature: (self, userHasSubscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userHasSubscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_OptionalDevicesAssistantView__createPreset", 
    "_OptionalDevicesAssistantView__isSuitableVehicle", 
    "_OptionalDevicesAssistantView__isVehicleDataAvailable", 
    "_OptionalDevicesAssistantView__onDataChanged", 
    "_OptionalDevicesAssistantView__onPresetSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_comp7onslaughtCtrl", 
    "_fillVehicleLoadoutsData", 
    "_itemsCache", 
    "_queueType", 
    "_removeListeners", 
    "_wotPlusCtrl", 
    "fillModel", 
    "onLoading", 
    "showHiddenState", 
    "showNoDataState", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset

- Kind: method
- Signature: (self, presetType, resultType, resultVehicle, loadouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "presetType", 
      "resultType", 
      "resultVehicle", 
      "loadouts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._fillVehicleLoadoutsData

- Kind: method
- Signature: (self, loadouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadouts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.showHiddenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.showNoDataState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.updateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/optional_devices_assistant/hangar.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PopularLoadoutsTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_optionalDevicesResultType", 
    "_vehCompDescr", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tanksetup/tooltips/popular_loadouts_tooltip.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._logger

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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.g_currentVehicle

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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.g_playerEvents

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

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresetsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getSelectedPresetType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.setOptionalDevicesAssistantPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.setState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.selectedPreset (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._addListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._fillVehicleLoadoutsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.fillModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.showHiddenState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.showNoDataState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:16Z | runtime_introspection | Read-only REPL inventory: 125 symbols and 132 relationships.
