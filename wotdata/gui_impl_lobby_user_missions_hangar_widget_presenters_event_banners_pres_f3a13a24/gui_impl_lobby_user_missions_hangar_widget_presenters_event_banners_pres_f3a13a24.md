# gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:11Z
- Symbols: 160
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "EventBannerModel", 
    "EventBannersContainer", 
    "EventBannersListModel", 
    "EventBannersPresenter", 
    "IEventsService", 
    "IHangarSpace", 
    "LOG_ERROR", 
    "OverlapCtrlMixin", 
    "TYPE_CHECKING", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "UserMissionGroups", 
    "ViewComponent", 
    "_MAX_BANNERS", 
    "_SPACE_CREATED_UPDATE_DELAY", 
    "absolute_import", 
    "dependency", 
    "json"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "APPEAR_NONE", 
    "APPEAR_PENDING", 
    "APPEAR_READY_TO_PLAY", 
    "BG_SIZE_BIG", 
    "BG_SIZE_MEDIUM", 
    "BG_SIZE_SMALL", 
    "_initialize", 
    "getAppearAnimationState", 
    "getBannerState", 
    "getBorderColor", 
    "getEventEndDate", 
    "getEventStartDate", 
    "getHasRewards", 
    "getHasTooltip", 
    "getIconsPath", 
    "getInProgressDescription", 
    "getIntroDescription", 
    "getIsMode", 
    "getName", 
    "getPluginPath", 
    "getShowTimerBeforeEventEnd", 
    "getTimerText", 
    "getTimerValue", 
    "getTitle", 
    "getVideosPath", 
    "setAppearAnimationState", 
    "setBannerState", 
    "setBorderColor", 
    "setEventEndDate", 
    "setEventStartDate", 
    "setHasRewards", 
    "setHasTooltip", 
    "setIconsPath", 
    "setInProgressDescription", 
    "setIntroDescription", 
    "setIsMode", 
    "setName", 
    "setPluginPath", 
    "setShowTimerBeforeEventEnd", 
    "setTimerText", 
    "setTimerValue", 
    "setTitle", 
    "setVideosPath"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getAppearAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getBannerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getBorderColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getEventEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getEventStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getHasRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getHasTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIconsPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getInProgressDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIntroDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIsMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getPluginPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getShowTimerBeforeEventEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTimerText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTimerValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getVideosPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setAppearAnimationState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setBannerState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setBorderColor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setEventEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setEventStartDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setHasRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setHasTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIconsPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setInProgressDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIntroDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIsMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setPluginPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setShowTimerBeforeEventEnd

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTimerText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTimerValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setVideosPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banner_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getBanners", 
    "getBannersType", 
    "onAppearAnimationPlayed", 
    "onEventClick", 
    "setBanners"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banners_list_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.getBanners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banners_list_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.getBannersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banners_list_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.setBanners

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/event_banners_list_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "GROUP", 
    "_EventBannersPresenter__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_allBannersOnDisappear", 
    "_delayedUpdateAfterSpaceCreated", 
    "_eventsService", 
    "_fillBannerModel", 
    "_finalize", 
    "_getEventEntries", 
    "_getEvents", 
    "_onAppearAnimationPlayed", 
    "_onBannerUpdate", 
    "_onEventClicked", 
    "_onEventsUpdated", 
    "_onLoading", 
    "_onSpaceCreate", 
    "_pickPendingAnimationIfExist", 
    "_rawUpdate", 
    "_updateBanner", 
    "createToolTipContent", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._allBannersOnDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._fillBannerModel

- Kind: method
- Signature: (self, banner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "banner"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._getEventEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onAppearAnimationPlayed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onBannerUpdate

- Kind: method
- Signature: (self, banner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "banner"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onEventClicked

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onEventsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._pickPendingAnimationIfExist

- Kind: method
- Signature: (self, bannerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bannerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._updateBanner

- Kind: method
- Signature: (self, banner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "banner"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_MIN_WINDOW_HEIGHT", 
    "_MIN_WINDOW_WIDTH", 
    "_OverlapCtrlMixin__ACTIVE_WINDOW_STATUSES", 
    "_OverlapCtrlMixin__RESTRICTED_LAYERS", 
    "_OverlapCtrlMixin__overlayCtrl", 
    "_finalize", 
    "_getEvents", 
    "_hangarSpace", 
    "_onOverlayStateChanged", 
    "_onSpaceCreate", 
    "_onVisibleRouteChanged", 
    "_onWindowStatusChanged", 
    "_rawUpdate", 
    "_updateAll", 
    "_updateViewModelIfNeeded", 
    "_updateWindowOverlapped", 
    "deferUpdate", 
    "hasDeferModelUpdate", 
    "initOverlapCtrl", 
    "isUpdateQueued", 
    "onWidgetUnmounted", 
    "queueUpdate", 
    "readyForAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onOverlayStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateViewModelIfNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateWindowOverlapped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.deferUpdate

- Kind: method
- Signature: (self, updMethod, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updMethod"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.initOverlapCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.isUpdateQueued

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.queueUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.readyForAnimations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EVENTS", 
    "MISSIONS", 
    "PERSONAL_MISSIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter._MAX_BANNERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter._SPACE_CREATED_UPDATE_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getBannerState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getBorderColor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getEventEndDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getEventStartDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getHasRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getHasTooltip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIconsPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getInProgressDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIntroDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIsMode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getPluginPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getShowTimerBeforeEventEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTimerText (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTimerValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getVideosPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setBannerState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setBorderColor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setEventEndDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setEventStartDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setHasRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setHasTooltip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIconsPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setInProgressDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIntroDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIsMode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setPluginPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setShowTimerBeforeEventEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTimerText (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTimerValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setVideosPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.getBanners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.getBannersType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.setBanners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._allBannersOnDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._fillBannerModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._getEventEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onBannerUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onEventClicked (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onEventsUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._pickPendingAnimationIfExist (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._updateBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionGroups — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:11Z | runtime_introspection | Read-only REPL inventory: 160 symbols and 161 relationships.
