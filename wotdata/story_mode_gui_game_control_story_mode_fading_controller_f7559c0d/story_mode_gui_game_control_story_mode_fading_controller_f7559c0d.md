# story_mode.gui.game_control.story_mode_fading_controller runtime API

- Module: story_mode.gui.game_control.story_mode_fading_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:03Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### story_mode.gui.game_control.story_mode_fading_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DefaultFadingCover", 
    "FadeManager", 
    "IS_STORY_MODE_FADE_IN_OUT_ON", 
    "IStoryModeFadingController", 
    "STORY_MODE_FADE_IN_DURATION", 
    "STORY_MODE_FADE_OUT_DURATION", 
    "StoryModeFadingController", 
    "StoryModeFadingCover", 
    "absolute_import", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover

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

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._fadingCompleteHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover", 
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

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover", 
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

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover", 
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

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.fadeIn

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover", 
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

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.fadeOut

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover", 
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

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover"
}

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager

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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._bringToFront

- Kind: method
- Signature: (self, framesLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._doHide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._doShow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._transit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._windowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.hide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.hideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.isAnimating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager", 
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

### story_mode.gui.game_control.story_mode_fading_controller.IS_STORY_MODE_FADE_IN_OUT_ON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController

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

### story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController.hide

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_fading_controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController.show

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_fading_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_fading_controller.STORY_MODE_FADE_IN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### story_mode.gui.game_control.story_mode_fading_controller.STORY_MODE_FADE_OUT_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController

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
    "story_mode.skeletons.story_mode_fading_controller.IStoryModeFadingController"
  ]
}

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController._getFadeManager

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_fading_controller.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController._hideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_fading_controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.hide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController", 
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

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_fading_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_fading_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/game_control/story_mode_fading_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController", 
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

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingCover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.DefaultFadingCover"
  ]
}

### story_mode.gui.game_control.story_mode_fading_controller.viewvalues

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

### story_mode.gui.game_control.story_mode_fading_controller.wg_async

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

### story_mode.gui.game_control.story_mode_fading_controller.wg_await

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

- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._fadingCompleteHandler (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._finalize (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._onLoading (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.fadeIn (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.fadeOut (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.viewModel (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover — INHERITS → gui.impl.common.fade_manager.ICover (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager._bringToFront (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager._doHide (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager._doShow (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager._transit (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager._windowStatusChanged (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager.destroy (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager.hide (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager.hideImmediately (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.FadeManager.show (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — DECLARES_PROPERTY → story_mode.gui.game_control.story_mode_fading_controller.FadeManager.isAnimating (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController.hide (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController.show (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController._getFadeManager (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController._hideImmediately (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.hide (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onDisconnected (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController — DECLARES_METHOD → story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.show (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController — INHERITS → story_mode.skeletons.story_mode_fading_controller.IStoryModeFadingController (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingCover — INHERITS → gui.impl.common.fade_manager.DefaultFadingCover (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:03Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 31 relationships.
