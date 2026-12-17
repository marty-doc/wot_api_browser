# gui.impl.lobby.page.header_state_presenter runtime API

- Module: gui.impl.lobby.page.header_state_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:29Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.header_state_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CallableDelayer", 
    "HeaderStateModel", 
    "HeaderStatePresenter", 
    "HeaderType", 
    "IRoutableView", 
    "LobbyStateFlags", 
    "Router", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "getLobbyStateMachine", 
    "logging", 
    "partial", 
    "typing"
  ]
}

### gui.impl.lobby.page.header_state_presenter.CallableDelayer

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

### gui.impl.lobby.page.header_state_presenter.CallableDelayer._CallableDelayer__removeWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.CallableDelayer", 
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

### gui.impl.lobby.page.header_state_presenter.CallableDelayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.CallableDelayer", 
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

### gui.impl.lobby.page.header_state_presenter.CallableDelayer.delayUntilEvent

- Kind: method
- Signature: (self, event, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.CallableDelayer", 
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

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getFeatures", 
    "getFeaturesType", 
    "getRouterType", 
    "router", 
    "setFeatures"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/header_state_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getFeatures

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/header_state_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getFeaturesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/header_state_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/header_state_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel"
}

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.setFeatures

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/header/header_state_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_HeaderStatePresenter__onStateChanged", 
    "_HeaderStatePresenter__processRouteChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._HeaderStatePresenter__onStateChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._HeaderStatePresenter__processRouteChange

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/header_state_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.HeaderType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "HANGAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.page.header_state_presenter.IRoutableView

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

### gui.impl.lobby.page.header_state_presenter.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.IRoutableView", 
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

### gui.impl.lobby.page.header_state_presenter.LobbyStateFlags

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

### gui.impl.lobby.page.header_state_presenter.Router

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Router__navigateBack", 
    "_Router__navigateTo", 
    "_Router__updateModel", 
    "_decodeJsonParams", 
    "_decodeStateId", 
    "_encodeParams", 
    "_encodeRoute", 
    "_getEvents", 
    "fini", 
    "init", 
    "routePrefix", 
    "setRoute"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.page.header_state_presenter.Router._Router__navigateBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router._Router__navigateTo

- Kind: method
- Signature: (self, navigationInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "navigationInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router._Router__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router._decodeJsonParams

- Kind: method
- Signature: (self, jsonParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router._decodeStateId

- Kind: method
- Signature: (self, route)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "route"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router._encodeParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router._encodeRoute

- Kind: method
- Signature: (self, stateId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.Router.routePrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

### gui.impl.lobby.page.header_state_presenter.Router.setRoute

- Kind: method
- Signature: (self, stateId, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateId", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent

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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent", 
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

### gui.impl.lobby.page.header_state_presenter._logger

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

### gui.impl.lobby.page.header_state_presenter.delayUntilParentWindowReady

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

### gui.impl.lobby.page.header_state_presenter.getLobbyStateMachine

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

### gui.impl.lobby.page.header_state_presenter.partial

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

- gui.impl.lobby.page.header_state_presenter.CallableDelayer — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.CallableDelayer — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.CallableDelayer.clear (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.CallableDelayer — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.CallableDelayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStateModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getFeatures (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getFeaturesType (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStateModel.setFeatures (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel — DECLARES_PROPERTY → gui.impl.lobby.page.header_state_presenter.HeaderStateModel.router (Runtime property descriptor)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._HeaderStatePresenter__onStateChanged (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._HeaderStatePresenter__processRouteChange (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.IRoutableView — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router._Router__navigateBack (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router._Router__navigateTo (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router._Router__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router._decodeJsonParams (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router._decodeStateId (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router._encodeParams (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router._encodeRoute (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router.fini (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router.init (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.Router.setRoute (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router — DECLARES_PROPERTY → gui.impl.lobby.page.header_state_presenter.Router.routePrefix (Runtime property descriptor)
- gui.impl.lobby.page.header_state_presenter.Router — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.header_state_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.header_state_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.header_state_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.header_state_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.header_state_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.page.header_state_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:29Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 62 relationships.
