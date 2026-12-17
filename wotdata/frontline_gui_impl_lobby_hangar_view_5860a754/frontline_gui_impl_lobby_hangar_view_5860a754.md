# frontline.gui.impl.lobby.hangar_view runtime API

- Module: frontline.gui.impl.lobby.hangar_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:21Z
- Symbols: 394
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.hangar_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "AccountStyles", 
    "AlertPresenter", 
    "BattleCarouselFilter", 
    "ClientSelectableCameraObject", 
    "CommonSoundSpaceSettings", 
    "CrewPresenter", 
    "EPIC_SOUND", 
    "EVENT_BUS_SCOPE", 
    "FLVehicleInventoryPresenter", 
    "FLVehiclesStatisticsPresenter", 
    "FrontlineHangar", 
    "FrontlineHangarAliases", 
    "FrontlineHangarWindow", 
    "FrontlineLoadoutPresenter", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_LOADING_STATE", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSelectableLogic", 
    "HangarSettingsModel", 
    "HangarSoundStates", 
    "HangarVehicleParamsPresenter", 
    "HeroTankPresenter", 
    "IRoutableView", 
    "IStatisticsCollector", 
    "KeyBindingsModel", 
    "LevelReservesTooltip", 
    "MainMenuPresenter", 
    "ManageableVehiclePlaylistsPresenter", 
    "Milestones", 
    "OptionalDevicesAssistantPresenter", 
    "PetObjectTooltipPresenter", 
    "R", 
    "REQ_CRITERIA", 
    "RandomHangarBlur", 
    "RouterModel", 
    "SettingsPresenter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "TeaserPresenter", 
    "VehicleFiltersDataProvider", 
    "VehicleMenuPresenter", 
    "VehiclePlaylistsPresenter", 
    "VehiclesFilterComponent", 
    "VehiclesInfoPresenter", 
    "ViewComponent", 
    "ViewKey", 
    "WindowFlags", 
    "WindowImpl", 
    "_createFrontlineCriteria", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "getMenuItems", 
    "nextTick", 
    "showLobbyMenu", 
    "typing"
  ]
}

### frontline.gui.impl.lobby.hangar_view.AccountStyles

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

### frontline.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AccountStyles", 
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

### frontline.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__updateCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AccountStyles", 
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

### frontline.gui.impl.lobby.hangar_view.AccountStyles.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AccountStyles"
}

### frontline.gui.impl.lobby.hangar_view.AccountStyles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AccountStyles", 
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

### frontline.gui.impl.lobby.hangar_view.AccountStyles.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AccountStyles", 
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

### frontline.gui.impl.lobby.hangar_view.AccountStyles.recalculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AccountStyles", 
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

### frontline.gui.impl.lobby.hangar_view.AccountStyles.vehiclesWith3DStyles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AccountStyles"
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_AlertPresenter__epicController", 
    "_AlertPresenter__itemsCache", 
    "_AlertPresenter__onClick", 
    "_AlertPresenter__onFightButtonUpdateEventHandler", 
    "_AlertPresenter__onInventoryUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_onPrimeTimeStatusUpdated", 
    "_updateModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/alert_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onFightButtonUpdateEventHandler

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/alert_presenter.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onInventoryUpdate

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/alert_presenter.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/alert_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/alert_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/alert_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._onPrimeTimeStatusUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/alert_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/alert_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.AlertPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.AlertPresenter"
}

### frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattleCarouselFilter__epicController", 
    "_BattleCarouselFilter__vehiclePlaylistsCtrl", 
    "_setCriteriaGroups"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject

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

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject", 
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

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject", 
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

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject", 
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

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject", 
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

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject", 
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

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject", 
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

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject", 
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

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject"
}

### frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject", 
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

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings", 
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

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings", 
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

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings", 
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

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings"
}

### frontline.gui.impl.lobby.hangar_view.CrewPresenter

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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addBonusSkills

- Kind: method
- Signature: (self, tman, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addMajorSkills

- Kind: method
- Signature: (self, tman, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addPerkModel

- Kind: method
- Signature: (self, skill, state, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addSkills

- Kind: method
- Signature: (self, tman, skills, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcVehicleBooster

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Kind: method
- Signature: (self, name, bonusType, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__findLessMasteredTman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getIdleCrewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getPerkState

- Kind: method
- Signature: (skill, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Kind: method
- Signature: (tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onOpenBarracks

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onOpenCrew

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Kind: method
- Signature: (self, model, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setCommanderBonus

- Kind: method
- Signature: (self, model, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Kind: method
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateCrewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._createTankmanModel

- Kind: method
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._getCrewPanelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.CrewPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.CrewPresenter"
}

### frontline.gui.impl.lobby.hangar_view.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.hangar_view.EVENT_BUS_SCOPE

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

### frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsBpEntityValid", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter"
  ]
}

### frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicle_inventory_presenter.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicle_inventory_presenter.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDailyXPFactor", 
    "_getMaxBpScore"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter"
  ]
}

### frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicles_statistics_presenter.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter._getMaxBpScore

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicles_statistics_presenter.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_FrontlineHangar__app", 
    "_FrontlineHangar__escapeHandler", 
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
    "createToolTipContent", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._FrontlineHangar__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._FrontlineHangar__escapeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar.blur

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar"
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangar.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangarAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FRONTLINE_BATTLE_RESULTS", 
    "FRONTLINE_LOBBY_HANGAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow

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

### frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_loadout_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_loadout_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_loadout_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.HANGAR_KEY_BINDINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.impl.lobby.hangar_view.HANGAR_LOADING_STATE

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

### frontline.gui.impl.lobby.hangar_view.HANGAR_VIEW_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic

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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSettingsModel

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

### frontline.gui.impl.lobby.hangar_view.HangarSettingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSettingsModel", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSettingsModel.allVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSettingsModel"
}

### frontline.gui.impl.lobby.hangar_view.HangarSettingsModel.getAllVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarSettingsModel", 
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

### frontline.gui.impl.lobby.hangar_view.HangarSoundStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_VEHICLES_OFF", 
    "ALL_VEHICLES_ON", 
    "PLACE", 
    "PLACE_GARAGE", 
    "SPACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter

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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getAdvancedParamTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getDefaultVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter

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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.HeroTankPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.HeroTankPresenter"
}

### frontline.gui.impl.lobby.hangar_view.IRoutableView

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

### frontline.gui.impl.lobby.hangar_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IRoutableView", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector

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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector", 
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

### frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.IStatisticsCollector"
}

### frontline.gui.impl.lobby.hangar_view.KeyBindingsModel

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

### frontline.gui.impl.lobby.hangar_view.KeyBindingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.KeyBindingsModel", 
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

### frontline.gui.impl.lobby.hangar_view.KeyBindingsModel.getVehicleMenuType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.KeyBindingsModel", 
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

### frontline.gui.impl.lobby.hangar_view.KeyBindingsModel.vehicleMenu

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.KeyBindingsModel"
}

### frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LevelReservesTooltip__epicController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tooltips/level_reserves_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip"
}

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter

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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._navigateTo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.MainMenuPresenter"
}

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ManageableVehiclePlaylistsPresenter__handleContextMenuClicked", 
    "_ManageableVehiclePlaylistsPresenter__onClose", 
    "_ManageableVehiclePlaylistsPresenter__onSelectVehicle", 
    "_ManageableVehiclePlaylistsPresenter__updateModel", 
    "_ManageableVehiclePlaylistsPresenter__vehiclePlaylistsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__handleContextMenuClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter"
}

### frontline.gui.impl.lobby.hangar_view.Milestones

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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter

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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance

- Kind: method
- Signature: (self, userHasSubscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PetObjectTooltipPresenter__getTooltipToShow", 
    "_PetObjectTooltipPresenter__onHoverInEvent", 
    "_PetObjectTooltipPresenter__onHoverOutEvent", 
    "_PetObjectTooltipPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getListeners", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow

- Kind: method
- Signature: (self, hoveredObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoveredObj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/pet_object_tooltip_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter"
}

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur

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

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur", 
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

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur", 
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

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur", 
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

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur", 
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

### frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RandomHangarBlur", 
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

### frontline.gui.impl.lobby.hangar_view.RouterModel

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

### frontline.gui.impl.lobby.hangar_view.RouterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel", 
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

### frontline.gui.impl.lobby.hangar_view.RouterModel.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel", 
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

### frontline.gui.impl.lobby.hangar_view.RouterModel.getRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel", 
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

### frontline.gui.impl.lobby.hangar_view.RouterModel.setParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel", 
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

### frontline.gui.impl.lobby.hangar_view.RouterModel.setRoute

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.RouterModel", 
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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter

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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__Any

- Kind: method
- Signature: (v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SettingsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SettingsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated

- Kind: method
- Signature: (self, settingsKey, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SettingsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onUpdateSetting

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SettingsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SettingsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SettingsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SettingsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SettingsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SettingsPresenter"
}

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter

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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onCursorOver3DScene

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onMoveSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.onFade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.onHighlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter"
}

### frontline.gui.impl.lobby.hangar_view.SubstateRouter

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

### frontline.gui.impl.lobby.hangar_view.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SubstateRouter", 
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

### frontline.gui.impl.lobby.hangar_view.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SubstateRouter", 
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

### frontline.gui.impl.lobby.hangar_view.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SubstateRouter", 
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

### frontline.gui.impl.lobby.hangar_view.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.SubstateRouter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter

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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onImageLoaded

- Kind: method
- Signature: (self, requestedTeaserID, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onTeaserReceived

- Kind: method
- Signature: (self, teaserData, showCallback, closeCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__prepareData

- Kind: method
- Signature: (self, teaserData, promoCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.TeaserPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.TeaserPresenter"
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleFiltersDataProvider__convertSection", 
    "_VehicleFiltersDataProvider__convertToModel", 
    "_VehicleFiltersDataProvider__onCarouselSettingsChange", 
    "_VehicleFiltersDataProvider__onCarouselTypeChanged", 
    "_VehicleFiltersDataProvider__onResetFilter", 
    "_VehicleFiltersDataProvider__onSaveFilter", 
    "_VehicleFiltersDataProvider__settingsCore", 
    "_VehicleFiltersDataProvider__updateCarousel", 
    "_VehicleFiltersDataProvider__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_generateMappings", 
    "_getBaseSpecialSection", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection

- Kind: method
- Signature: (self, sectionKey, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionKey", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._generateMappings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getBaseSpecialSection

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter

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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter.cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

### frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehiclePlaylistsPresenter__closeDialog", 
    "_VehiclePlaylistsPresenter__goBack", 
    "_VehiclePlaylistsPresenter__onCreatePlaylist", 
    "_VehiclePlaylistsPresenter__onDeletePlaylist", 
    "_VehiclePlaylistsPresenter__onDirtyClean", 
    "_VehiclePlaylistsPresenter__onDirtyEditFlagChanged", 
    "_VehiclePlaylistsPresenter__onDiscardAndExit", 
    "_VehiclePlaylistsPresenter__onEnabledStatusChanged", 
    "_VehiclePlaylistsPresenter__onGoToAboutVehicle", 
    "_VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded", 
    "_VehiclePlaylistsPresenter__onModifyPlaylist", 
    "_VehiclePlaylistsPresenter__onOpenDeleteConfirm", 
    "_VehiclePlaylistsPresenter__onOpenImportConfirm", 
    "_VehiclePlaylistsPresenter__onPlaylistSaved", 
    "_VehiclePlaylistsPresenter__onSavePlaylist", 
    "_VehiclePlaylistsPresenter__onSelectPlaylist", 
    "_VehiclePlaylistsPresenter__performPlaylistCreation", 
    "_VehiclePlaylistsPresenter__performPlaylistDeletion", 
    "_VehiclePlaylistsPresenter__refillModel", 
    "_VehiclePlaylistsPresenter__showDeleteConfirmDialog", 
    "_VehiclePlaylistsPresenter__showImportConfirmDialog", 
    "_VehiclePlaylistsPresenter__showParamDialog", 
    "_VehiclePlaylistsPresenter__vehiclePlaylistsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getSelectedID", 
    "_onLoading", 
    "_setSelectedID"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded

- Kind: method
- Signature: (self, playlistStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playlistStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved

- Kind: method
- Signature: (self, playlistID, playlist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playlistID", 
      "playlist"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playlistID", 
      "playlistData", 
      "skipRedirect"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion

- Kind: method
- Signature: (self, playlistID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playlistID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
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

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._setSelectedID

- Kind: method
- Signature: (self, plID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent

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

### frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent", 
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

### frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent", 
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

### frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._setCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent", 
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

### frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent"
}

### frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent", 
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

### frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent", 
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

### frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent"
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent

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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent"
}

### frontline.gui.impl.lobby.hangar_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.ViewComponent", 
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

### frontline.gui.impl.lobby.hangar_view.ViewKey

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

### frontline.gui.impl.lobby.hangar_view.WindowFlags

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

### frontline.gui.impl.lobby.hangar_view.WindowImpl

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

### frontline.gui.impl.lobby.hangar_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl", 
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

### frontline.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl", 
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

### frontline.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl", 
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

### frontline.gui.impl.lobby.hangar_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl", 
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

### frontline.gui.impl.lobby.hangar_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl", 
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

### frontline.gui.impl.lobby.hangar_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl", 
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

### frontline.gui.impl.lobby.hangar_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl", 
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

### frontline.gui.impl.lobby.hangar_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.hangar_view.WindowImpl"
}

### frontline.gui.impl.lobby.hangar_view._createFrontlineCriteria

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
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/hangar_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.hangar_view.app_getter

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

### frontline.gui.impl.lobby.hangar_view.g_currentPreviewVehicle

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

### frontline.gui.impl.lobby.hangar_view.g_currentVehicle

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

### frontline.gui.impl.lobby.hangar_view.g_playerEvents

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

### frontline.gui.impl.lobby.hangar_view.getLobbyStateMachine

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

### frontline.gui.impl.lobby.hangar_view.getMenuItems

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

### frontline.gui.impl.lobby.hangar_view.nextTick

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

### frontline.gui.impl.lobby.hangar_view.showLobbyMenu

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

- frontline.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AccountStyles.destroy (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AccountStyles.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AccountStyles.recalculate (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.AccountStyles.criteria (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.AccountStyles — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.AccountStyles — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onClick (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onFightButtonUpdateEventHandler (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AlertPresenter._AlertPresenter__onInventoryUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AlertPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AlertPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AlertPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AlertPresenter._onPrimeTimeStatusUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.AlertPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.AlertPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.AlertPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter._setCriteriaGroups (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.BattleCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.setState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject.state (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._make (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.name (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._createTankmanModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.CrewPresenter.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.CrewPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.CrewPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FLVehicleInventoryPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FLVehiclesStatisticsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangarAliases — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow._onReady (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangarWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._FrontlineHangar__escapeHandler (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._onShown (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._subscribe (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._unsubscribe (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineHangar.getRouterModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.FrontlineHangar._FrontlineHangar__app (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.FrontlineHangar.blur (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineHangar — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.FrontlineLoadoutPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HANGAR_LOADING_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic.init (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSelectableLogic — INHERITS → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarSettingsModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSettingsModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSettingsModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarSettingsModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.HangarSettingsModel.allVehicles (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.HangarSettingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarSoundStates — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onInteractorUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._HangarVehicleParamsPresenter__onItemUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getComparator (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter.updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HangarVehicleParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.HeroTankPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.HeroTankPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.IRoutableView — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IRoutableView.getRouterModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.getSessionData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.getStatistics (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.init (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.reset (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.start (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.stop (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.IStatisticsCollector.update (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.KeyBindingsModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.KeyBindingsModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.KeyBindingsModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.KeyBindingsModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.KeyBindingsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.LevelReservesTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._navigateTo (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.MainMenuPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.MainMenuPresenter — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__handleContextMenuClicked (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ManageableVehiclePlaylistsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.prepare (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__getTooltipToShow (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverInEvent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._PetObjectTooltipPresenter__onHoverOutEvent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.PetObjectTooltipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.destroy (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.disable (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.enable (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RandomHangarBlur.init (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RandomHangarBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.RouterModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RouterModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RouterModel.getParams (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RouterModel.getRoute (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RouterModel.setParams (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.RouterModel.setRoute (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.RouterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SettingsPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SettingsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SettingsPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.SettingsPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.SettingsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.SpaceInteractionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SubstateRouter.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SubstateRouter.init (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SubstateRouter.isObservingState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.SubstateRouter.onEnterState (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__clear (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onClick (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onImageLoaded (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__onTeaserReceived (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter._TeaserPresenter__prepareData (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.TeaserPresenter.prepare (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.TeaserPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.TeaserPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._generateMappings (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehicleMenuPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getSelectedID (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._setSelectedID (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.destroy (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.criteria (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.VehiclesInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._constructChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._getChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._getRoot (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._initChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._prepareChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._prepareChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._registerChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._removeChildren (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._setChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent._unregisterChild (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent.prepare (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.ViewComponent.setEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.ViewComponent.dependencies (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.ViewComponent.dependents (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.WindowImpl._onClosed (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.WindowImpl._onMinimize (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.WindowImpl.cascade (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.WindowImpl.center (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.hangar_view.WindowImpl.move (Runtime class dictionary)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.WindowImpl.area (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — DECLARES_PROPERTY → frontline.gui.impl.lobby.hangar_view.WindowImpl.windowModel (Runtime property descriptor)
- frontline.gui.impl.lobby.hangar_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view.app_getter — INHERITS → __builtin__.property (Runtime class __bases__)
- frontline.gui.impl.lobby.hangar_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- frontline.gui.impl.lobby.hangar_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.impl.lobby.hangar_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- frontline.gui.impl.lobby.hangar_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- frontline.gui.impl.lobby.hangar_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.hangar_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:21Z | runtime_introspection | Read-only REPL inventory: 394 symbols and 396 relationships.
