# gui.impl.lobby.page.navigation_presenter runtime API

- Module: gui.impl.lobby.page.navigation_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:30Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.navigation_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ButtonType", 
    "CallableDelayer", 
    "EventsHandler", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "NavigationBarInfoButton", 
    "NavigationBarModel", 
    "NavigationPresenter", 
    "ViewComponent", 
    "_INFO_ACTION_INDEX_KEY", 
    "_NAVIGATION_ACTION_TARGET_KEY", 
    "_logger", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "getLobbyStateMachine", 
    "logging", 
    "partial", 
    "showHangar", 
    "typing"
  ]
}

### gui.impl.lobby.page.navigation_presenter.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DROP_LIST", 
    "INFO", 
    "QUESTION", 
    "VIDEO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.page.navigation_presenter.CallableDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CallableDelayer__removeWrapper", 
    "_CleanupWrapper", 
    "clear", 
    "delayUntilEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.page.navigation_presenter.CallableDelayer._CallableDelayer__removeWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.CallableDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.CallableDelayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.CallableDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.CallableDelayer.delayUntilEvent

- Kind: method
- Signature: (self, event, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.CallableDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.page.navigation_presenter.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.page.navigation_presenter.LobbyStateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getLabel", 
    "getTooltipBody", 
    "getTooltipHeader", 
    "getType", 
    "setLabel", 
    "setTooltipBody", 
    "setTooltipHeader", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_info_button.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BACK_NAVIGATION", 
    "GARAGE_NAVIGATION", 
    "_initialize", 
    "getBackNavigationAllowed", 
    "getBackNavigationDescription", 
    "getInfoButtons", 
    "getInfoButtonsType", 
    "getPageTitle", 
    "onInfoAction", 
    "onNavigate", 
    "setBackNavigationAllowed", 
    "setBackNavigationDescription", 
    "setInfoButtons", 
    "setPageTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getBackNavigationAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getBackNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getInfoButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getInfoButtonsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getPageTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setBackNavigationAllowed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setBackNavigationDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setInfoButtons

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setPageTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/navigation_bar_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_NavigationPresenter__DESC_TO_BUTTON_TYPE", 
    "_NavigationPresenter__onInfoAction", 
    "_NavigationPresenter__onNavigate", 
    "_NavigationPresenter__processRouteChange", 
    "_NavigationPresenter__routeChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__onInfoAction

- Kind: method
- Signature: (self, infoAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "infoAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__onNavigate

- Kind: method
- Signature: (self, navigationAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "navigationAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__processRouteChange

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__routeChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/navigation_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent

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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent", 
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

### gui.impl.lobby.page.navigation_presenter._INFO_ACTION_INDEX_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.page.navigation_presenter._NAVIGATION_ACTION_TARGET_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.page.navigation_presenter._logger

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

### gui.impl.lobby.page.navigation_presenter.delayUntilParentWindowReady

- Kind: function
- Signature: (delayer, view, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "delayer", 
      "view", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.navigation_presenter.getLobbyStateMachine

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

### gui.impl.lobby.page.navigation_presenter.partial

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

### gui.impl.lobby.page.navigation_presenter.showHangar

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
    "first_line": 525, 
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

- gui.impl.lobby.page.navigation_presenter.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.CallableDelayer.clear (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.EventsHandler — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton._initialize (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getLabel (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getTooltipBody (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getType (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setLabel (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setTooltipBody (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setType (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getBackNavigationAllowed (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getInfoButtons (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getInfoButtonsType (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getPageTitle (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setBackNavigationAllowed (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setInfoButtons (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setPageTitle (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__onInfoAction (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__processRouteChange (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__routeChanged (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.NavigationPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.navigation_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.navigation_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.navigation_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.navigation_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.navigation_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.page.navigation_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:30Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 70 relationships.
