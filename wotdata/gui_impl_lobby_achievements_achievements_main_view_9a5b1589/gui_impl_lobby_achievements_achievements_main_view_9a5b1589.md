# gui.impl.lobby.achievements.achievements_main_view runtime API

- Module: gui.impl.lobby.achievements.achievements_main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:16Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### gui.impl.lobby.achievements.achievements_main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AchievementMainView", 
    "AchievementsMainViewModel", 
    "AchievementsViewCtx", 
    "AchievementsViews", 
    "BaseAchievementView", 
    "EVENT_BUS_SCOPE", 
    "R", 
    "SubModelPresenter", 
    "VIEW_ALIAS", 
    "ViewImpl", 
    "ViewSettings", 
    "_PresentersMap", 
    "_SubModelInfo", 
    "events", 
    "g_eventBus", 
    "namedtuple", 
    "partial", 
    "typing", 
    "uniprof", 
    "weakref"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_AchievementMainView__contentPresentersMap", 
    "_AchievementMainView__regionName", 
    "_AchievementMainView__registerSubModels", 
    "_AchievementMainView__switchSubView", 
    "_AchievementMainView__switchSubViewEventHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getListeners", 
    "_onClose", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__registerSubModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__switchSubView

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__switchSubViewEventHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.currentPresenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementMainView"
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "achievementsModel", 
    "getAchievementsModelType", 
    "getIsOtherPlayer", 
    "getSummaryModelType", 
    "getViewType", 
    "onClose", 
    "setIsOtherPlayer", 
    "setViewType", 
    "summaryModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_main_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.achievementsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getAchievementsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_main_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getIsOtherPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_main_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getSummaryModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_main_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getViewType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_main_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.setIsOtherPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_main_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.setViewType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_main_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.summaryModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel"
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AchievementsViewCtx(menuName, userID, closeCallback)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "closeCallback", 
    "menuName", 
    "userID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx", 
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

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AchievementsViewCtx object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx", 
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

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AchievementsViewCtx object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx", 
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

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.closeCallback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.menuName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.userID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx"
}

### gui.impl.lobby.achievements.achievements_main_view.AchievementsViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "SUMMARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_ctx", 
    "_finalize", 
    "_getEvents", 
    "_onClose", 
    "currentPresenter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView.currentPresenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
}

### gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView"
}

### gui.impl.lobby.achievements.achievements_main_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.achievements_main_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

### gui.impl.lobby.achievements.achievements_main_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view.ViewSettings"
}

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PresentersMap__loadAchievements", 
    "_PresentersMap__loadSummary", 
    "_PresentersMap__makeSubModel", 
    "_PresentersMap__tryToLoadPresenter", 
    "clear", 
    "itervalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__loadAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__loadSummary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__makeSubModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "viewAlias", 
      "loader", 
      "customPredicate"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__tryToLoadPresenter

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view._PresentersMap.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/achievements_main_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_SubModelInfo(ID, presenter, canBeLoaded)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "canBeLoaded", 
    "presenter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.ID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo", 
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

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SubModelInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo", 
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

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SubModelInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo", 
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

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.canBeLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

### gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.presenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.achievements_main_view._SubModelInfo"
}

### gui.impl.lobby.achievements.achievements_main_view.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.achievements.achievements_main_view.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__registerSubModels (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__switchSubView (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._AchievementMainView__switchSubViewEventHandler (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._getListeners (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._onClose (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.AchievementMainView.currentPresenter (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementMainView — INHERITS → gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getAchievementsModelType (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getIsOtherPlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getSummaryModelType (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.getViewType (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.setIsOtherPlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.setViewType (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.achievementsModel (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel.summaryModel (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsMainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._asdict (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._make (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx._replace (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.closeCallback (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.menuName (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx.userID (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViewCtx — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.AchievementsViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._getEvents (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView._onClose (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView.currentPresenter (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.BaseAchievementView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__loadAchievements (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__loadSummary (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__makeSubModel (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._PresentersMap._PresentersMap__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._PresentersMap.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._PresentersMap.itervalues (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._PresentersMap — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._make (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo — DECLARES_METHOD → gui.impl.lobby.achievements.achievements_main_view._SubModelInfo._replace (Runtime class dictionary)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.ID (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.canBeLoaded (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo — DECLARES_PROPERTY → gui.impl.lobby.achievements.achievements_main_view._SubModelInfo.presenter (Runtime property descriptor)
- gui.impl.lobby.achievements.achievements_main_view._SubModelInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.achievements_main_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.achievements.achievements_main_view — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.impl.lobby.achievements.achievements_main_view — IMPORTS → typing (Runtime module namespace reference)
- gui.impl.lobby.achievements.achievements_main_view — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:16Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 94 relationships.
