# gui.impl.common.fade_manager runtime API

- Module: gui.impl.common.fade_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:09Z
- Symbols: 236
- Resources: 0

## Runtime symbols

### gui.impl.common.fade_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncEventWithTimout", 
    "AsyncSemaphore", 
    "BRING_TO_FRONT_FRAMES_COUNT", 
    "BattleReplay", 
    "BigWorld", 
    "BrokenPromiseError", 
    "DefaultFadingCover", 
    "FADE_IN_DURATION", 
    "FADE_OUT_DURATION", 
    "FadeManager", 
    "FadingCoverViewModel", 
    "FadingCoverWindow", 
    "IAppLoader", 
    "ICover", 
    "IFadingController", 
    "IGuiLoader", 
    "PyResAccessor", 
    "R", 
    "UseFading", 
    "View", 
    "ViewSettings", 
    "WAIT_FOR_EVENT_TIMEOUT", 
    "Window", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowSettings", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "await_callback", 
    "dependency", 
    "dispatcherFadeWrapper", 
    "events", 
    "forwardAsFuture", 
    "g_eventBus", 
    "logging", 
    "time", 
    "typing", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

### gui.impl.common.fade_manager.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### gui.impl.common.fade_manager.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncEventWithTimout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "set", 
    "update", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncEvent"
  ]
}

### gui.impl.common.fade_manager.AsyncEventWithTimout.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEventWithTimout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncEventWithTimout.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEventWithTimout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncEventWithTimout.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncEventWithTimout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncSemaphore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cancel", 
    "acquire", 
    "destroy", 
    "release"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### gui.impl.common.fade_manager.AsyncSemaphore._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncSemaphore.acquire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncSemaphore.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.AsyncSemaphore.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.BRING_TO_FRONT_FRAMES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.fade_manager.BrokenPromiseError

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

### gui.impl.common.fade_manager.DefaultFadingCover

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

### gui.impl.common.fade_manager.DefaultFadingCover._fadingCompleteHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover", 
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

### gui.impl.common.fade_manager.DefaultFadingCover._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover", 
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

### gui.impl.common.fade_manager.DefaultFadingCover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover", 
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

### gui.impl.common.fade_manager.DefaultFadingCover.fadeIn

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover", 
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

### gui.impl.common.fade_manager.DefaultFadingCover.fadeOut

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover", 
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

### gui.impl.common.fade_manager.DefaultFadingCover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover"
}

### gui.impl.common.fade_manager.FADE_IN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.common.fade_manager.FADE_OUT_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.common.fade_manager.FadeManager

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

### gui.impl.common.fade_manager.FadeManager._bringToFront

- Kind: method
- Signature: (self, framesLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadeManager._doHide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadeManager._doShow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadeManager._transit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadeManager._windowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadeManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadeManager.hide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadeManager.hideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadeManager.isAnimating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

### gui.impl.common.fade_manager.FadeManager.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadeManager", 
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

### gui.impl.common.fade_manager.FadingCoverViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBackground", 
    "getFadeInDuration", 
    "getFadeOutDuration", 
    "getIsVisible", 
    "onFadingInComplete", 
    "onFadingOutComplete", 
    "setBackground", 
    "setFadeInDuration", 
    "setFadeOutDuration", 
    "setIsVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.common.fade_manager.FadingCoverViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverViewModel.getBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverViewModel.getFadeInDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverViewModel.getFadeOutDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverViewModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverViewModel.setBackground

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverViewModel.setFadeInDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverViewModel.setFadeOutDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverViewModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cover", 
    "_preloaded", 
    "fadeIn", 
    "fadeOut", 
    "preload"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.common.fade_manager.FadingCoverWindow._cover

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.FadingCoverWindow"
}

### gui.impl.common.fade_manager.FadingCoverWindow.fadeIn

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverWindow.fadeOut

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.FadingCoverWindow.preload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.fade_manager.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.ICover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fadeIn", 
    "fadeOut"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.fade_manager.ICover.fadeIn

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.ICover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.ICover.fadeOut

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.ICover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IFadingController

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

### gui.impl.common.fade_manager.IFadingController.hide

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IFadingController", 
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

### gui.impl.common.fade_manager.IFadingController.show

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IFadingController", 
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

### gui.impl.common.fade_manager.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.fade_manager.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

### gui.impl.common.fade_manager.PyResAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.impl.common.fade_manager.PyResAccessor.dyn

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.


Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dyn(*args, **kwargs)\nOverloaded function.\n\n1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nReturn the child node named `attr` (str) or indexed `attr` (int),\nwithout raising if it doesn't exist - check the result's validity\n(bool(node)) before using it.\n\n2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nReturn the child node named/indexed `attr`, or `default` (or the\n'invalid' node if `default` is None) when no such child exists.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.common.fade_manager.PyResAccessor.exists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).


Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "exists(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node has an actual resource attached (not just a folder).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.common.fade_manager.PyResAccessor.isValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).


Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isValid(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node is a valid, currently available resource (same as bool()).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.common.fade_manager.PyResAccessor.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.


Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: _wulf.ResAccessor) -> list\n\nReturn a list of (name, ResAccessor) tuples for every currently\navailable direct child.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.common.fade_manager.PyResAccessor.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.


Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: _wulf.ResAccessor) -> list\n\nReturn the list of this node's direct child names.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.common.fade_manager.PyResAccessor.length

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).


Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "length(self: _wulf.ResAccessor) -> int\n\nReturn the number of direct children of this node (same as len()).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.common.fade_manager.PyResAccessor.num

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.


Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "num(*args, **kwargs)\nOverloaded function.\n\n1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nAlias for dyn(attr) - access a child whose name is a digit-prefixed\n(e.g. numeric) key.\n\n2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nAlias for dyn(attr, default) - access a child whose name is a\ndigit-prefixed (e.g. numeric) key, with a fallback default.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.common.fade_manager.PyResAccessor.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.


Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: _wulf.ResAccessor) -> list\n\nReturn a list of ResAccessor for every currently available direct child.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.common.fade_manager.UseFading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_callback", 
    "_currentFunctions", 
    "_fadeManager", 
    "_hide", 
    "_layer", 
    "_show", 
    "_waitForLayoutReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.fade_manager.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__args", 
    "_View__eventManager", 
    "_View__isFocused", 
    "_View__isShown", 
    "_View__kwargs", 
    "_View__showingStatus", 
    "_View__soundExtension", 
    "_View__viewModel", 
    "_View__viewStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cOnViewEventReceived", 
    "_cReady", 
    "_cShowingStatusChanged", 
    "_cViewStatusChanged", 
    "_finalize", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "_swapStates", 
    "addChild", 
    "canBeClosed", 
    "checkViewFlags", 
    "createContextMenu", 
    "createPopOver", 
    "createToolTip", 
    "destroy", 
    "destroyWindow", 
    "getChild", 
    "getChildView", 
    "getParentView", 
    "getParentWindow", 
    "getViewModel", 
    "getWindow", 
    "hide", 
    "isFocused", 
    "layer", 
    "layoutID", 
    "load", 
    "onFocusChanged", 
    "onShowingStatusChanged", 
    "onStatusChanged", 
    "removeChild", 
    "setChildView", 
    "sharedLayoutID", 
    "show", 
    "showingStatus", 
    "soundManager", 
    "uniqueID", 
    "viewFlags", 
    "viewStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.common.fade_manager.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.common.fade_manager.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.common.fade_manager.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.common.fade_manager.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "childId", 
      "view", 
      "loadImmediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "childId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "childId", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resourceID", 
      "view", 
      "chFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.ViewSettings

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

### gui.impl.common.fade_manager.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.ViewSettings", 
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

### gui.impl.common.fade_manager.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

### gui.impl.common.fade_manager.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

### gui.impl.common.fade_manager.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

### gui.impl.common.fade_manager.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

### gui.impl.common.fade_manager.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

### gui.impl.common.fade_manager.WAIT_FOR_EVENT_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.common.fade_manager.Window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### gui.impl.common.fade_manager.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.Window", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.WindowFlags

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

### gui.impl.common.fade_manager.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.common.fade_manager.WindowSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowSettings__proxy", 
    "areaID", 
    "clear", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent", 
    "proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.fade_manager.WindowSettings.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.fade_manager.WindowSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/window.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.WindowSettings.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.ownerViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.common.fade_manager._logger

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

### gui.impl.common.fade_manager.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.dispatcherFadeWrapper

- Kind: function
- Signature: (func, fadeCtx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "fadeCtx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.common.fade_manager.forwardAsFuture

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.fade_manager.wg_async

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

### gui.impl.common.fade_manager.wg_await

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

### gui.impl.common.fade_manager.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- gui.impl.common.fade_manager.AsyncEventWithTimout — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEventWithTimout.set (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEventWithTimout — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEventWithTimout.update (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEventWithTimout — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEventWithTimout.wait (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEventWithTimout — INHERITS → wg_async.AsyncEvent (Runtime class __bases__)
- gui.impl.common.fade_manager.AsyncEvent — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEvent.set (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.common.fade_manager.AsyncSemaphore — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncSemaphore._cancel (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncSemaphore — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncSemaphore.acquire (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncSemaphore — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncSemaphore.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncSemaphore — DECLARES_METHOD → gui.impl.common.fade_manager.AsyncSemaphore.release (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncSemaphore — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.common.fade_manager.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.common.fade_manager.DefaultFadingCover — DECLARES_METHOD → gui.impl.common.fade_manager.DefaultFadingCover._fadingCompleteHandler (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover — DECLARES_METHOD → gui.impl.common.fade_manager.DefaultFadingCover._finalize (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover — DECLARES_METHOD → gui.impl.common.fade_manager.DefaultFadingCover._onLoading (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover — DECLARES_METHOD → gui.impl.common.fade_manager.DefaultFadingCover.fadeIn (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover — DECLARES_METHOD → gui.impl.common.fade_manager.DefaultFadingCover.fadeOut (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover — DECLARES_PROPERTY → gui.impl.common.fade_manager.DefaultFadingCover.viewModel (Runtime property descriptor)
- gui.impl.common.fade_manager.DefaultFadingCover — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.common.fade_manager.DefaultFadingCover — INHERITS → gui.impl.common.fade_manager.ICover (Runtime class __bases__)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager._bringToFront (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager._doHide (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager._doShow (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager._transit (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager._windowStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager.hide (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager.hideImmediately (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_METHOD → gui.impl.common.fade_manager.FadeManager.show (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager — DECLARES_PROPERTY → gui.impl.common.fade_manager.FadeManager.isAnimating (Runtime property descriptor)
- gui.impl.common.fade_manager.FadeManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel._initialize (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel.getBackground (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel.getFadeInDuration (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel.getFadeOutDuration (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel.getIsVisible (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel.setBackground (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel.setFadeInDuration (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel.setFadeOutDuration (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverViewModel.setIsVisible (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.fade_manager.FadingCoverWindow — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverWindow.fadeIn (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverWindow — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverWindow.fadeOut (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverWindow — DECLARES_METHOD → gui.impl.common.fade_manager.FadingCoverWindow.preload (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverWindow — DECLARES_PROPERTY → gui.impl.common.fade_manager.FadingCoverWindow._cover (Runtime property descriptor)
- gui.impl.common.fade_manager.FadingCoverWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.fini (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.init (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.ICover — DECLARES_METHOD → gui.impl.common.fade_manager.ICover.fadeIn (Runtime class dictionary)
- gui.impl.common.fade_manager.ICover — DECLARES_METHOD → gui.impl.common.fade_manager.ICover.fadeOut (Runtime class dictionary)
- gui.impl.common.fade_manager.ICover — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.IFadingController — DECLARES_METHOD → gui.impl.common.fade_manager.IFadingController.hide (Runtime class dictionary)
- gui.impl.common.fade_manager.IFadingController — DECLARES_METHOD → gui.impl.common.fade_manager.IFadingController.show (Runtime class dictionary)
- gui.impl.common.fade_manager.IFadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_METHOD → gui.impl.common.fade_manager.IGuiLoader.init (Runtime class dictionary)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — DECLARES_PROPERTY → gui.impl.common.fade_manager.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.PyResAccessor — DECLARES_METHOD → gui.impl.common.fade_manager.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor — DECLARES_METHOD → gui.impl.common.fade_manager.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor — DECLARES_METHOD → gui.impl.common.fade_manager.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor — DECLARES_METHOD → gui.impl.common.fade_manager.PyResAccessor.items (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor — DECLARES_METHOD → gui.impl.common.fade_manager.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor — DECLARES_METHOD → gui.impl.common.fade_manager.PyResAccessor.length (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor — DECLARES_METHOD → gui.impl.common.fade_manager.PyResAccessor.num (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor — DECLARES_METHOD → gui.impl.common.fade_manager.PyResAccessor.values (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.common.fade_manager.UseFading — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.ViewSettings — DECLARES_METHOD → gui.impl.common.fade_manager.ViewSettings.clear (Runtime class dictionary)
- gui.impl.common.fade_manager.ViewSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.ViewSettings.flags (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.ViewSettings.model (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._cFini (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._cFocusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._cInit (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._cReady (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._finalize (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._initialize (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._onFocus (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._onHidden (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._onLoaded (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._onLoading (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._onReady (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._onShown (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._swapShowingStates (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View._swapStates (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.addChild (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.canBeClosed (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.checkViewFlags (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.createContextMenu (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.createPopOver (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.createToolTip (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.destroyWindow (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.getChild (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.getChildView (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.getParentView (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.getParentWindow (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.getViewModel (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.getWindow (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.hide (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.load (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.removeChild (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.setChildView (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_METHOD → gui.impl.common.fade_manager.View.show (Runtime class dictionary)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.isFocused (Runtime property descriptor)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.layer (Runtime property descriptor)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.layoutID (Runtime property descriptor)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.showingStatus (Runtime property descriptor)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.soundManager (Runtime property descriptor)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.uniqueID (Runtime property descriptor)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.viewFlags (Runtime property descriptor)
- gui.impl.common.fade_manager.View — DECLARES_PROPERTY → gui.impl.common.fade_manager.View.viewStatus (Runtime property descriptor)
- gui.impl.common.fade_manager.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.common.fade_manager.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.fade_manager.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.common.fade_manager.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_METHOD → gui.impl.common.fade_manager.WindowSettings.clear (Runtime class dictionary)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.areaID (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.content (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.decorator (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.flags (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.layer (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.name (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.parent (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — DECLARES_PROPERTY → gui.impl.common.fade_manager.WindowSettings.proxy (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._cFini (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._cInit (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._cReady (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._cResized (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._finalize (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._initialize (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._onContentReady (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._onContentReleased (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._onFocus (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._onHidden (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._onReady (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._onShown (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.canBeClosed (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.getName (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.hide (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.isHidden (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.isModal (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.load (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.reload (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.resetLayer (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.setContent (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.setDecorator (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.setLayer (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.setParent (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.show (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_METHOD → gui.impl.common.fade_manager.Window.tryFocus (Runtime class dictionary)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.content (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.decorator (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.globalPosition (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.isFocused (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.isReady (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.layer (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.modalityFlag (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.parent (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.position (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.showingStatus (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.size (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.stateFlag (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.typeFlag (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.uniqueID (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.windowFlags (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — DECLARES_PROPERTY → gui.impl.common.fade_manager.Window.windowStatus (Runtime property descriptor)
- gui.impl.common.fade_manager.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.common.fade_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.common.fade_manager — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.impl.common.fade_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.common.fade_manager — IMPORTS → adisp (Runtime module namespace reference)
- gui.impl.common.fade_manager — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.common.fade_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.common.fade_manager — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.common.fade_manager — IMPORTS → time (Runtime module namespace reference)
- gui.impl.common.fade_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:09Z | runtime_introspection | Read-only REPL inventory: 236 symbols and 235 relationships.
