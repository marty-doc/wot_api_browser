# comp7.gui.impl.lobby.hangar.comp7_hangar runtime API

- Module: comp7.gui.impl.lobby.hangar.comp7_hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:15Z
- Symbols: 416
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.hangar.comp7_hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "AccountStyles", 
    "AlertMessagePresenter", 
    "COMP7_HANGAR_ALIASES", 
    "ClientSelectableCameraObject", 
    "Comp7CarouselFilter", 
    "Comp7CoreVehicleFiltersDataProvider", 
    "Comp7Hangar", 
    "Comp7HangarWindow", 
    "Comp7LoadoutPresenter", 
    "Comp7OptionalDevicesAssistantPresenter", 
    "Comp7RoleSkillSlotPresenter", 
    "Comp7UserMissionsPresenter", 
    "Comp7VehiclesInfoPresenter", 
    "CrewPresenter", 
    "EVENT_BUS_SCOPE", 
    "EasyTankEquipPresenter", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_LOADING_STATE", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSelectableLogic", 
    "HangarSettingsModel", 
    "HangarVehicleParamsPresenter", 
    "HeroTankPresenter", 
    "IHangarSpace", 
    "IRoutableView", 
    "IStatisticsCollector", 
    "KeyBindingsModel", 
    "MainMenuPresenter", 
    "Milestones", 
    "R", 
    "RANDOM_HANGAR_SOUND_SPACE", 
    "RandomHangarBlur", 
    "RouterModel", 
    "SchedulePresenter", 
    "SeasonModifierPresenter", 
    "SettingsPresenter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "TeaserPresenter", 
    "VehicleInventoryPresenter", 
    "VehicleMenuPresenter", 
    "VehiclesFilterComponent", 
    "VehiclesStatisticsPresenter", 
    "ViewComponent", 
    "ViewKey", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "getComp7Criteria", 
    "getLobbyStateMachine", 
    "getMenuItems", 
    "logging", 
    "nextTick", 
    "showLobbyMenu", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles._AccountStyles__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles._AccountStyles__updateCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.recalculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.vehiclesWith3DStyles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AlertMessagePresenter__comp7Controller", 
    "_AlertMessagePresenter__getAlertState", 
    "_AlertMessagePresenter__onClick", 
    "_AlertMessagePresenter__updateAlertData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._AlertMessagePresenter__getAlertState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/alert_message_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._AlertMessagePresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/alert_message_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._AlertMessagePresenter__updateAlertData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/alert_message_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/alert_message_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/alert_message_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.COMP7_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "clickedObject", 
      "cameraName", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7CoreVehicleFiltersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBaseSpecialSection"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7CoreVehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/hangar/presenters/comp7_core_vehicle_filters_presenter.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_Comp7Hangar__app", 
    "_Comp7Hangar__createSelectableLogic", 
    "_Comp7Hangar__escapeHandler", 
    "_Comp7Hangar__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_initialize", 
    "_onLoading", 
    "_onShown", 
    "_subscribe", 
    "_unsubscribe", 
    "blur", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._Comp7Hangar__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._Comp7Hangar__createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._Comp7Hangar__escapeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar.blur

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7HangarWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onReady", 
    "_statsCollector"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7HangarWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7HangarWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/comp7_hangar.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7LoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7LoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/presenters/comp7_loadout_presenter.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7OptionalDevicesAssistantPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7RoleSkillSlotPresenter__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController", 
    "_roleSkillTooltipId"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter._roleSkillTooltipId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7UserMissionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CHILDREN", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7UserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7VehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7VehiclesInfoPresenter__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7VehiclesInfoPresenter._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7VehiclesInfoPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_CrewPresenter__addBonusSkills", 
    "_CrewPresenter__addMajorSkills", 
    "_CrewPresenter__addPerkModel", 
    "_CrewPresenter__addSkills", 
    "_CrewPresenter__buildConfirmationMessage", 
    "_CrewPresenter__calcOptDeviceBonuses", 
    "_CrewPresenter__calcVehicleBonusDetails", 
    "_CrewPresenter__calcVehicleBooster", 
    "_CrewPresenter__createVehicleBonusDetail", 
    "_CrewPresenter__findLessMasteredTman", 
    "_CrewPresenter__getIdleCrewState", 
    "_CrewPresenter__getPerkState", 
    "_CrewPresenter__getVehicleCrewBoosters", 
    "_CrewPresenter__idleCrewXPUpdated", 
    "_CrewPresenter__isTankmanTrainedForVehicle", 
    "_CrewPresenter__itemsCache", 
    "_CrewPresenter__lobbyContext", 
    "_CrewPresenter__onAccelerateCrewTrainingConfirmed", 
    "_CrewPresenter__onCacheResync", 
    "_CrewPresenter__onDogMoreInfoClick", 
    "_CrewPresenter__onOpenBarracks", 
    "_CrewPresenter__onOpenCrew", 
    "_CrewPresenter__onToggleAcceleratedTraining", 
    "_CrewPresenter__onToggleIntensiveTraining", 
    "_CrewPresenter__onVehicleChanged", 
    "_CrewPresenter__onWotPlusStatusChanged", 
    "_CrewPresenter__setBrotherhoodBonus", 
    "_CrewPresenter__setCommanderBonus", 
    "_CrewPresenter__setEquipmentsBonuses", 
    "_CrewPresenter__updateAcceleratedTraining", 
    "_CrewPresenter__updateCrewModel", 
    "_CrewPresenter__updateIntensiveTraining", 
    "_CrewPresenter__updateModel", 
    "_CrewPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel", 
    "_getCallbacks", 
    "_getCrewPanelState", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__addBonusSkills

- Kind: method
- Signature: (self, tman, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tman", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__addMajorSkills

- Kind: method
- Signature: (self, tman, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tman", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__addPerkModel

- Kind: method
- Signature: (self, skill, state, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skill", 
      "state", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__addSkills

- Kind: method
- Signature: (self, tman, skills, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tman", 
      "skills", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Kind: method
- Signature: (self, name, bonusType, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "bonusType", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__getIdleCrewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__getPerkState

- Kind: method
- Signature: (skill, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skill", 
      "tman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Kind: method
- Signature: (tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onOpenBarracks

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onOpenCrew

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Kind: method
- Signature: (self, model, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__setCommanderBonus

- Kind: method
- Signature: (self, model, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Kind: method
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "man", 
      "tankman", 
      "battleBoosterBonus", 
      "vehicleBonusDetails", 
      "vehicleCrewBoosterBonusDetails", 
      "optDeviceBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__updateCrewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._createTankmanModel

- Kind: method
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tman", 
      "battleBoosterBonus", 
      "isQuickTrainingEnabled", 
      "vehicleBonusDetails", 
      "vehicleCrewBoosterBonusDetails", 
      "optDeviceBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._getCrewPanelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EVENT_BUS_SCOPE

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

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_EasyTankEquipPresenter__appLoader", 
    "_EasyTankEquipPresenter__apply", 
    "_EasyTankEquipPresenter__applyCrew", 
    "_EasyTankEquipPresenter__applyEasyTankEquipPresets", 
    "_EasyTankEquipPresenter__clear", 
    "_EasyTankEquipPresenter__clearProposal", 
    "_EasyTankEquipPresenter__closeConfirmator", 
    "_EasyTankEquipPresenter__createSpecialTooltip", 
    "_EasyTankEquipPresenter__easyTankEquipCtrl", 
    "_EasyTankEquipPresenter__finalizeBottomContent", 
    "_EasyTankEquipPresenter__finalizeCards", 
    "_EasyTankEquipPresenter__finalizeProviders", 
    "_EasyTankEquipPresenter__getCardsLogInfo", 
    "_EasyTankEquipPresenter__getCrewPresetDataForApplying", 
    "_EasyTankEquipPresenter__getPresetsDataForApplying", 
    "_EasyTankEquipPresenter__initializeBottomContent", 
    "_EasyTankEquipPresenter__initializeCards", 
    "_EasyTankEquipPresenter__initializeProviders", 
    "_EasyTankEquipPresenter__itemsCache", 
    "_EasyTankEquipPresenter__onClose", 
    "_EasyTankEquipPresenter__onDealPanelCancelled", 
    "_EasyTankEquipPresenter__onDealPanelConfirmed", 
    "_EasyTankEquipPresenter__onExit", 
    "_EasyTankEquipPresenter__onInventoryUpdate", 
    "_EasyTankEquipPresenter__onItemsCacheSyncCompleted", 
    "_EasyTankEquipPresenter__onMoneyUpdated", 
    "_EasyTankEquipPresenter__onSelectProposal", 
    "_EasyTankEquipPresenter__onSettingsChange", 
    "_EasyTankEquipPresenter__onSwapSlots", 
    "_EasyTankEquipPresenter__onSwitchPreset", 
    "_EasyTankEquipPresenter__saveAccountSettings", 
    "_EasyTankEquipPresenter__update", 
    "_EasyTankEquipPresenter__updateCardsBalances", 
    "_EasyTankEquipPresenter__updateDealPanelPrices", 
    "_EasyTankEquipPresenter__updateTTC", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "copyVehicle", 
    "createToolTip", 
    "onEntered", 
    "onExit", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__apply

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew

- Kind: method
- Signature: (self, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crew"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip

- Kind: method
- Signature: (self, tooltipId, specialArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tooltipId", 
      "specialArgs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.copyVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.onEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HANGAR_KEY_BINDINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HANGAR_LOADING_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HANGAR_VIEW_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCursorOver3dScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "allVehicles", 
    "getAllVehiclesType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/hangar_settings_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel.allVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel.getAllVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/hangar_settings_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HangarVehicleParamsPresenter__loadoutController", 
    "_HangarVehicleParamsPresenter__onInteractorUpdated", 
    "_HangarVehicleParamsPresenter__onItemUpdated", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getComparator", 
    "_getDefaultVehicle", 
    "_getEvents", 
    "_getVehicle", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateModel"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getDefaultVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hangar_vehicle_params_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HeroTankPresenter__clearMarkers", 
    "_HeroTankPresenter__fillHeroTank", 
    "_HeroTankPresenter__getCorrectedMarkerPosition", 
    "_HeroTankPresenter__itemsCache", 
    "_HeroTankPresenter__onCacheResync", 
    "_HeroTankPresenter__space", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IRoutableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/routable_view.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "andStop"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "initialState", 
      "showSummaryNow"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "arenaUniqueID", 
      "arenaTeam", 
      "randomEvents", 
      "blArenaPeriod"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getVehicleMenuType", 
    "vehicleMenu"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/key_bindings_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel.getVehicleMenuType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/key_bindings_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel.vehicleMenu

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_MainMenuPresenter__clansMenuItemExists", 
    "_MainMenuPresenter__lobbyContext", 
    "_MainMenuPresenter__onServerSettingsChanged", 
    "_MainMenuPresenter__removeClanIconFromMemory", 
    "_MainMenuPresenter__requestClanEmblem", 
    "_MainMenuPresenter__techTreeEventsListener", 
    "_MainMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_navigateTo", 
    "_onLoading", 
    "onClanEmblem32x32Received", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._navigateTo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RANDOM_HANGAR_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RandomHangarBlur__blurCtrl", 
    "_RandomHangarBlur__handleSpaceChange", 
    "_RandomHangarBlur__hangarSpace", 
    "destroy", 
    "disable", 
    "enable", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/blur.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getRoute", 
    "navigateBack", 
    "navigateTo", 
    "setParams", 
    "setRoute"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel.getRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel.setParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel.setRoute

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SchedulePresenter__addListeners", 
    "_SchedulePresenter__comp7Controller", 
    "_SchedulePresenter__onScheduleUpdated", 
    "_SchedulePresenter__removeListeners", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter._SchedulePresenter__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/schedule_presenter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter._SchedulePresenter__onScheduleUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/schedule_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter._SchedulePresenter__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/schedule_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/schedule_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SeasonModifierPresenter__comp7Controller", 
    "_SeasonModifierPresenter__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter._SeasonModifierPresenter__updateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/season_modifier_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/season_modifier_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/season_modifier_presenter.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/season_modifier_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SettingsPresenter__Any", 
    "_SettingsPresenter__fillModel", 
    "_SettingsPresenter__onAccountSettingsUpdated", 
    "_SettingsPresenter__onUpdateSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._SettingsPresenter__Any

- Kind: method
- Signature: (v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._SettingsPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated

- Kind: method
- Signature: (self, settingsKey, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsKey", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._SettingsPresenter__onUpdateSetting

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/settings_presenter.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fade3DEntityAndHideTT", 
    "_finalize", 
    "_getEvents", 
    "_highlight3DEntityAndShowTT", 
    "_onCursorOver3DScene", 
    "_onLoading", 
    "_onMoveSpace", 
    "onFade3DEntity", 
    "onHighlight3DEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._onCursorOver3DScene

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._onMoveSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter.onFade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter.onHighlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SALE_PROMO_TYPE", 
    "_TeaserPresenter__clear", 
    "_TeaserPresenter__onClick", 
    "_TeaserPresenter__onClose", 
    "_TeaserPresenter__onImageLoaded", 
    "_TeaserPresenter__onTeaserReceived", 
    "_TeaserPresenter__prepareData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_promoController", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byUser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded

- Kind: method
- Signature: (self, requestedTeaserID, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestedTeaserID", 
      "image"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Kind: method
- Signature: (self, teaserData, showCallback, closeCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teaserData", 
      "showCallback", 
      "closeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__prepareData

- Kind: method
- Signature: (self, teaserData, promoCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teaserData", 
      "promoCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/teaser_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_VehicleInventoryPresenter__battlePass", 
    "_VehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_VehicleInventoryPresenter__getTelecomRentStatus", 
    "_VehicleInventoryPresenter__invalidateSelectedVehicle", 
    "_VehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_VehicleInventoryPresenter__lobbyContext", 
    "_VehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_VehicleInventoryPresenter__onBuySlot", 
    "_VehicleInventoryPresenter__onCacheResync", 
    "_VehicleInventoryPresenter__onGoBuyVehicle", 
    "_VehicleInventoryPresenter__onGoRecoverVehicle", 
    "_VehicleInventoryPresenter__onSelectVehicle", 
    "_VehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_VehicleInventoryPresenter__onTokensUpdated", 
    "_VehicleInventoryPresenter__onVehicleChanged", 
    "_VehicleInventoryPresenter__updateModel", 
    "_VehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_autoSelectVehicle", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._autoSelectVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleMenuPresenter__hangarGuiCtrl", 
    "_VehicleMenuPresenter__hangarSpace", 
    "_VehicleMenuPresenter__initMenuEntries", 
    "_VehicleMenuPresenter__onNavigate", 
    "_VehicleMenuPresenter__onVehicleChanged", 
    "_VehicleMenuPresenter__onVehicleChanging", 
    "_VehicleMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "cameraController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter.cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehiclesFilterComponent__createVehiclesDict", 
    "_VehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_setCriteria", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent._setCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_VehiclesStatisticsPresenter__battlePass", 
    "_VehiclesStatisticsPresenter__convertToStatisticsModel", 
    "_VehiclesStatisticsPresenter__fillVehicles", 
    "_VehiclesStatisticsPresenter__getVehicleStatus", 
    "_VehiclesStatisticsPresenter__isVehicleProBoosted", 
    "_VehiclesStatisticsPresenter__itemsCache", 
    "_VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated", 
    "_VehiclesStatisticsPresenter__onPlatoonMembersUpdate", 
    "_VehiclesStatisticsPresenter__onPrbSwitch", 
    "_VehiclesStatisticsPresenter__onRestBonusUpdated", 
    "_VehiclesStatisticsPresenter__onUpdateVehicles", 
    "_VehiclesStatisticsPresenter__onVehicleClientStateChanged", 
    "_VehiclesStatisticsPresenter__onWotPlusDataChanged", 
    "_VehiclesStatisticsPresenter__platoonCtrl", 
    "_VehiclesStatisticsPresenter__rentalsCtrl", 
    "_VehiclesStatisticsPresenter__restBonusCtrl", 
    "_VehiclesStatisticsPresenter__updateVehicles", 
    "_VehiclesStatisticsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getDailyXPFactor", 
    "_getEvents", 
    "_getMaxBpScore", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel

- Kind: method
- Signature: (self, vehicle, accountRandomStats, prestigeLevel, isProBoosted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "accountRandomStats", 
      "prestigeLevel", 
      "isProBoosted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated

- Kind: method
- Signature: (self, updates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._getMaxBpScore

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent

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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent", 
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

### comp7.gui.impl.lobby.hangar.comp7_hangar.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl"
}

### comp7.gui.impl.lobby.hangar.comp7_hangar._logger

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

### comp7.gui.impl.lobby.hangar.comp7_hangar.app_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.g_currentPreviewVehicle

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

### comp7.gui.impl.lobby.hangar.comp7_hangar.g_currentVehicle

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

### comp7.gui.impl.lobby.hangar.comp7_hangar.g_playerEvents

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

### comp7.gui.impl.lobby.hangar.comp7_hangar.getComp7Criteria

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_shared.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.getLobbyStateMachine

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

### comp7.gui.impl.lobby.hangar.comp7_hangar.getMenuItems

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
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/utils.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.nextTick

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.comp7_hangar.showLobbyMenu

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 530, 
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

- comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.recalculate (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.criteria (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AccountStyles — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._AlertMessagePresenter__getAlertState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._AlertMessagePresenter__onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._AlertMessagePresenter__updateAlertData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.AlertMessagePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.COMP7_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject.state (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7CarouselFilter — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7CoreVehicleFiltersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7CoreVehicleFiltersDataProvider — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7HangarWindow — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7HangarWindow._onReady (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7HangarWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._Comp7Hangar__createSelectableLogic (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._Comp7Hangar__escapeHandler (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._onShown (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._subscribe (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._unsubscribe (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar.getRouterModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar._Comp7Hangar__app (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar.blur (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7Hangar — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7LoadoutPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7LoadoutPresenter._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7LoadoutPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7OptionalDevicesAssistantPresenter — INHERITS → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7RoleSkillSlotPresenter — INHERITS → comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7UserMissionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7VehiclesInfoPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7VehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Comp7VehiclesInfoPresenter — INHERITS → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._createTankmanModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.CrewPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__apply (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clear (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__update (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.onExit (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.copyVehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.EasyTankEquipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HANGAR_LOADING_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSelectableLogic — INHERITS → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel.allVehicles (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarSettingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getComparator (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter.updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HangarVehicleParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.HeroTankPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.refreshSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.removeVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.spaceLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updateVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.inited (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.isModelLoaded (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.isPremium (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.space (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.spaceID (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.spaceInited (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.spacePath (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.videoCameraController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace.visibilityMask (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IRoutableView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IRoutableView.getRouterModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.getSessionData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.getStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.reset (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.start (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector.update (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.KeyBindingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._navigateTo (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.MainMenuPresenter — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur.disable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur.enable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RandomHangarBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel.getParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel.getRoute (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel.setParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel.setRoute (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.RouterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter._SchedulePresenter__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter._SchedulePresenter__onScheduleUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter._SchedulePresenter__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SchedulePresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter._SeasonModifierPresenter__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SeasonModifierPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SettingsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SpaceInteractionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter.isObservingState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter.onEnterState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.TeaserPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleInventoryPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehicleMenuPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent.criteria (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.VehiclesStatisticsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl._onClosed (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl._onDecoratorReady (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl._onMinimize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.cascade (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.center (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.move (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.area (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl.windowModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.comp7_hangar.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar.app_getter — INHERITS → __builtin__.property (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.comp7_hangar — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.hangar.comp7_hangar — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- comp7.gui.impl.lobby.hangar.comp7_hangar — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.impl.lobby.hangar.comp7_hangar — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7.gui.impl.lobby.hangar.comp7_hangar — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7.gui.impl.lobby.hangar.comp7_hangar — IMPORTS → gui.shared.events (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.comp7_hangar — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.comp7_hangar — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.comp7_hangar — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:15Z | runtime_introspection | Read-only REPL inventory: 416 symbols and 419 relationships.
