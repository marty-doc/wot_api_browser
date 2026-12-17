# gui.game_control.fading_controller runtime API

- Module: gui.game_control.fading_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:30Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.game_control.fading_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DefaultFadingCover", 
    "FadeManager", 
    "FadingController", 
    "IFadingController", 
    "absolute_import", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.game_control.fading_controller.DefaultFadingCover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fadingCompleteHandler", 
    "_finalize", 
    "_onComplete", 
    "_onLoading", 
    "fadeIn", 
    "fadeOut", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "gui.impl.common.fade_manager.ICover"
  ]
}

### gui.game_control.fading_controller.DefaultFadingCover._fadingCompleteHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.DefaultFadingCover._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.DefaultFadingCover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.fading_controller.DefaultFadingCover.fadeIn

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.DefaultFadingCover.fadeOut

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.DefaultFadingCover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover"
}

### gui.game_control.fading_controller.FadeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_appLoader", 
    "_bringToFront", 
    "_coverFactory", 
    "_currentWindow", 
    "_doHide", 
    "_doShow", 
    "_gui", 
    "_isDestroyed", 
    "_layer", 
    "_semaphore", 
    "_transit", 
    "_windowStatusChanged", 
    "destroy", 
    "hide", 
    "hideImmediately", 
    "isAnimating", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.fading_controller.FadeManager._bringToFront

- Kind: method
- Signature: (self, framesLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "framesLeft"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadeManager._doHide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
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

### gui.game_control.fading_controller.FadeManager._doShow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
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

### gui.game_control.fading_controller.FadeManager._transit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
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

### gui.game_control.fading_controller.FadeManager._windowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadeManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadeManager.hide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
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

### gui.game_control.fading_controller.FadeManager.hideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadeManager.isAnimating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

### gui.game_control.fading_controller.FadeManager.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadeManager", 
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

### gui.game_control.fading_controller.FadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFadeManager", 
    "_hideImmediately", 
    "hide", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFadingController"
  ]
}

### gui.game_control.fading_controller.FadingController._getFadeManager

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/fading_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadingController._hideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/fading_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadingController.hide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadingController", 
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

### gui.game_control.fading_controller.FadingController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/fading_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadingController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/fading_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadingController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/fading_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.FadingController.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.FadingController", 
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

### gui.game_control.fading_controller.IFadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.fading_controller.IFadingController.hide

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.IFadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.IFadingController.show

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.fading_controller.IFadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.fading_controller.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.fading_controller.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.game_control.fading_controller.DefaultFadingCover — DECLARES_METHOD → gui.game_control.fading_controller.DefaultFadingCover._fadingCompleteHandler (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover — DECLARES_METHOD → gui.game_control.fading_controller.DefaultFadingCover._finalize (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover — DECLARES_METHOD → gui.game_control.fading_controller.DefaultFadingCover._onLoading (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover — DECLARES_METHOD → gui.game_control.fading_controller.DefaultFadingCover.fadeIn (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover — DECLARES_METHOD → gui.game_control.fading_controller.DefaultFadingCover.fadeOut (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover — DECLARES_PROPERTY → gui.game_control.fading_controller.DefaultFadingCover.viewModel (Runtime property descriptor)
- gui.game_control.fading_controller.DefaultFadingCover — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.game_control.fading_controller.DefaultFadingCover — INHERITS → gui.impl.common.fade_manager.ICover (Runtime class __bases__)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager._bringToFront (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager._doHide (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager._doShow (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager._transit (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager._windowStatusChanged (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager.destroy (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager.hide (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager.hideImmediately (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_METHOD → gui.game_control.fading_controller.FadeManager.show (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager — DECLARES_PROPERTY → gui.game_control.fading_controller.FadeManager.isAnimating (Runtime property descriptor)
- gui.game_control.fading_controller.FadeManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.fading_controller.FadingController — DECLARES_METHOD → gui.game_control.fading_controller.FadingController._getFadeManager (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController — DECLARES_METHOD → gui.game_control.fading_controller.FadingController._hideImmediately (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController — DECLARES_METHOD → gui.game_control.fading_controller.FadingController.hide (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController — DECLARES_METHOD → gui.game_control.fading_controller.FadingController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController — DECLARES_METHOD → gui.game_control.fading_controller.FadingController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController — DECLARES_METHOD → gui.game_control.fading_controller.FadingController.onDisconnected (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController — DECLARES_METHOD → gui.game_control.fading_controller.FadingController.show (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController — INHERITS → skeletons.gui.game_control.IFadingController (Runtime class __bases__)
- gui.game_control.fading_controller.IFadingController — DECLARES_METHOD → gui.game_control.fading_controller.IFadingController.hide (Runtime class dictionary)
- gui.game_control.fading_controller.IFadingController — DECLARES_METHOD → gui.game_control.fading_controller.IFadingController.show (Runtime class dictionary)
- gui.game_control.fading_controller.IFadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:30Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 30 relationships.
