# gui.Scaleform.framework.ScopeControllers runtime API

- Module: gui.Scaleform.framework.ScopeControllers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:35Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.ScopeControllers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CallableDelayer", 
    "ComponentEvent", 
    "DisposableEntity", 
    "EVENT_BUS_SCOPE", 
    "GlobalScopeController", 
    "ScopeController", 
    "ScopeControllerError", 
    "ScopeTemplates", 
    "SoftException", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "findFirst", 
    "g_eventBus"
  ]
}

### gui.Scaleform.framework.ScopeControllers.CallableDelayer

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

### gui.Scaleform.framework.ScopeControllers.CallableDelayer._CallableDelayer__removeWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.CallableDelayer", 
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

### gui.Scaleform.framework.ScopeControllers.CallableDelayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.CallableDelayer", 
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

### gui.Scaleform.framework.ScopeControllers.CallableDelayer.delayUntilEvent

- Kind: method
- Signature: (self, event, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.CallableDelayer", 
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

### gui.Scaleform.framework.ScopeControllers.ComponentEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMPONENT_REGISTERED", 
    "COMPONENT_UNREGISTERED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DisposableEntity__changeStateTo", 
    "_DisposableEntity__invalidatePostponedState", 
    "_destroy", 
    "_dispose", 
    "_invalidate", 
    "_needToBeDisposed", 
    "_populate", 
    "create", 
    "destroy", 
    "getState", 
    "isCreated", 
    "isDisposed", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._DisposableEntity__changeStateTo

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._DisposableEntity__invalidatePostponedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._needToBeDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.isCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.isDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DisposableEntity.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.ScopeControllers.EVENT_BUS_SCOPE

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

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GlobalScopeController__componentRegisteringHandler", 
    "_GlobalScopeController__componentUnRegisteringHandler", 
    "_GlobalScopeController__removeCustomScope", 
    "_dispose", 
    "_handleViewDispose", 
    "_populate", 
    "addView"
  ], 
  "bases": [
    "gui.Scaleform.framework.ScopeControllers.ScopeController"
  ]
}

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__componentRegisteringHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__componentUnRegisteringHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__removeCustomScope

- Kind: method
- Signature: (self, view, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._handleViewDispose

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController.addView

- Kind: method
- Signature: (self, pyView, addAsGlobal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyView", 
      "addAsGlobal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_ScopeController__clearLoadingViews", 
    "_ScopeController__clearViewsFrom", 
    "_ScopeController__destroyViews", 
    "_ScopeController__destroyViewsFrom", 
    "_ScopeController__getLoadingViews", 
    "_ScopeController__handleSubControllerDispose", 
    "_ScopeController__removeAllSubControllers", 
    "_ScopeController__removeSubController", 
    "_ScopeController__searchOwnerAndCreateControllerChain", 
    "_dispose", 
    "_getScopeControllerForScope", 
    "_handleViewDispose", 
    "addLoadingView", 
    "addSubController", 
    "addView", 
    "extractScopeFromView", 
    "findViews", 
    "getCurrentType", 
    "getLoadingViewByKey", 
    "getLoadingViewsByScope", 
    "getLoadingViewsByType", 
    "getScopeControllerForScopeType", 
    "getViewByKey", 
    "isViewLoading", 
    "mainView", 
    "removeLoadingView", 
    "removeSubScopeController", 
    "switchMainView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__clearLoadingViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__clearViewsFrom

- Kind: method
- Signature: (cls, views)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "views"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__destroyViews

- Kind: method
- Signature: (self, newMainView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMainView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__destroyViewsFrom

- Kind: method
- Signature: (self, views, newMainView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "views", 
      "newMainView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__getLoadingViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__handleSubControllerDispose

- Kind: method
- Signature: (self, subController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subController"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__removeAllSubControllers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__removeSubController

- Kind: method
- Signature: (self, subController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subController"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__searchOwnerAndCreateControllerChain

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._getScopeControllerForScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._handleViewDispose

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.addLoadingView

- Kind: method
- Signature: (self, pyView, addAsGlobal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyView", 
      "addAsGlobal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.addSubController

- Kind: method
- Signature: (self, scopeController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scopeController"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.addView

- Kind: method
- Signature: (self, pyView, addAsGlobal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyView", 
      "addAsGlobal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.extractScopeFromView

- Kind: method
- Signature: (cls, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.findViews

- Kind: method
- Signature: (self, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getCurrentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewsByScope

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scopeType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewsByType

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getScopeControllerForScopeType

- Kind: method
- Signature: (self, scopeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scopeType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getViewByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.isViewLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyView", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.mainView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.removeLoadingView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.removeSubScopeController

- Kind: method
- Signature: (self, scopeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scopeType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.switchMainView

- Kind: method
- Signature: (self, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeControllers.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ScopeControllers.ScopeControllerError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.Scaleform.framework.ScopeControllers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.framework.ScopeControllers.delayUntilParentWindowReady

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

### gui.Scaleform.framework.ScopeControllers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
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

- gui.Scaleform.framework.ScopeControllers.CallableDelayer — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.CallableDelayer — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.CallableDelayer.clear (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.CallableDelayer — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.CallableDelayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.ComponentEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity._DisposableEntity__changeStateTo (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity._DisposableEntity__invalidatePostponedState (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity._destroy (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity._dispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity._needToBeDisposed (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity._populate (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity.create (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity.destroy (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity.getState (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity.isCreated (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity.isDisposed (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.DisposableEntity.validate (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__componentRegisteringHandler (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__componentUnRegisteringHandler (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__removeCustomScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.GlobalScopeController._dispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.GlobalScopeController._handleViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.GlobalScopeController._populate (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.GlobalScopeController.addView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController — INHERITS → gui.Scaleform.framework.ScopeControllers.ScopeController (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.ScopeControllerError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__clearLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__clearViewsFrom (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__destroyViews (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__destroyViewsFrom (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__getLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__handleSubControllerDispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__removeAllSubControllers (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__removeSubController (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__searchOwnerAndCreateControllerChain (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._dispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._getScopeControllerForScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController._handleViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.addSubController (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.addView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.extractScopeFromView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.findViews (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.getCurrentType (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewByKey (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewsByScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewsByType (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.getScopeControllerForScopeType (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.getViewByKey (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.isViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.removeLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.removeSubScopeController (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_METHOD → gui.Scaleform.framework.ScopeControllers.ScopeController.switchMainView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController — DECLARES_PROPERTY → gui.Scaleform.framework.ScopeControllers.ScopeController.mainView (Runtime property descriptor)
- gui.Scaleform.framework.ScopeControllers.ScopeController — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:35Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 60 relationships.
