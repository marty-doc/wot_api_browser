# holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter runtime API

- Module: holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:53Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EventBannersContainer", 
    "GladeFirState", 
    "HangarBannerPresenter", 
    "HoHangarBannerModel", 
    "HolidayEventBanner", 
    "HolidayOpsAtmospherePresenter", 
    "IEventsService", 
    "IS_ROMAN_NUMBERS_ALLOWED", 
    "IUserMissionPlugin", 
    "R", 
    "ViewComponent", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.GladeFirState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_HangarBannerPresenter__eventService", 
    "_PLUGIN_DESTROY_DELAY", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getBannerPosition", 
    "_getEvents", 
    "_onBannerUpdated", 
    "_onClick", 
    "_onLoading", 
    "_pendingDestroyCallbackId", 
    "getDependencies", 
    "getPathToResource", 
    "getViewAlias", 
    "isPluginEnabled", 
    "startListening", 
    "stopListening", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._getBannerPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onBannerUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getDependencies

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.isPluginEnabled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.startListening

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.stopListening

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getCurrentPoints", 
    "getIsRomanNumbersAllowed", 
    "getLevel", 
    "getMaxPoints", 
    "getPosition", 
    "onClick", 
    "setCurrentPoints", 
    "setIsRomanNumbersAllowed", 
    "setLevel", 
    "setMaxPoints", 
    "setPosition"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model.EventBannerModel"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getIsRomanNumbersAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getMaxPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setIsRomanNumbersAllowed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setMaxPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/user_missions/ho_hangar_banner_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "NAME", 
    "_HolidayEventBanner__eventsService", 
    "_HolidayEventBanner__hoController", 
    "_HolidayEventBanner__onServerSettingsChanged", 
    "_HolidayEventBanner__onUpdate", 
    "createToolTipContent", 
    "fillModel", 
    "getPluginPath", 
    "isEntryPointAvailable", 
    "onAppear", 
    "onAppearAnimationPlayed", 
    "onDisappear", 
    "onUpdateFinished", 
    "onVisibilityChanged", 
    "playAppearAnim", 
    "prepare", 
    "startPersistentListening", 
    "stopPersistentListening"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.custom_event_banner.CustomEventBanner"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner._HolidayEventBanner__onServerSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner._HolidayEventBanner__onUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.getPluginPath

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.isEntryPointAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.stopPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getLevelProgress

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getNextLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getReachedLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.isMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IS_ROMAN_NUMBERS_ALLOWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PLUGIN_DESTROY_DELAY", 
    "_missionsContainerService", 
    "_onUpdate", 
    "_pendingDestroyCallbackId", 
    "_performUpdate", 
    "cancelPendingUpdates", 
    "getDependencies", 
    "getPathToResource", 
    "getViewAlias", 
    "isPluginEnabled", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin._onUpdate

- Kind: method
- Signature: (cls, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin._performUpdate

- Kind: method
- Signature: (cls, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.cancelPendingUpdates

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getDependencies

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.isPluginEnabled

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.startListening

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.stopListening

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.getEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.events (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.GladeFirState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._getBannerPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onBannerUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getDependencies (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getPathToResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getViewAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.isPluginEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model.EventBannerModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner._HolidayEventBanner__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner._HolidayEventBanner__onUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.getPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.isEntryPointAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onAppear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onDisappear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.stopPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.playAppearAnim (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.custom_event_banner.CustomEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.getEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.getEntryData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.updateEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin._onUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin._performUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.cancelPendingUpdates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getDependencies (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getPathToResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getViewAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.isPluginEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:53Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 100 relationships.
