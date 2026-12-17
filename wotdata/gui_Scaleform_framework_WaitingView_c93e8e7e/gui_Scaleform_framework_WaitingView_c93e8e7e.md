# gui.Scaleform.framework.WaitingView runtime API

- Module: gui.Scaleform.framework.WaitingView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:41Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.WaitingView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IWaitingWidget", 
    "InputHandler", 
    "Keys", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "WaitingView", 
    "WaitingViewMeta", 
    "absolute_import", 
    "backport"
  ]
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "cancelCallback", 
    "hideWaiting", 
    "setBackgroundImage", 
    "setCallback", 
    "showWaiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.setBackgroundImage

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.setCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget", 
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
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "messageID", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.LOG_ERROR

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

### gui.Scaleform.framework.WaitingView.WaitingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "cancelCallback", 
    "destroy", 
    "handleKeyUpEvent", 
    "hideWaiting", 
    "setBackgroundImage", 
    "setCallback", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WaitingViewMeta.WaitingViewMeta", 
    "skeletons.gui.app_loader.IWaitingWidget"
  ]
}

### gui.Scaleform.framework.WaitingView.WaitingView.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/WaitingView.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingView.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/WaitingView.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingView.handleKeyUpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/WaitingView.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingView.hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/WaitingView.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingView.setBackgroundImage

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/WaitingView.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingView.setCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView", 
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
    "filename": "scripts/client/gui/Scaleform/framework/WaitingView.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingView.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "messageID", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/WaitingView.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_hideWaitingS", 
    "as_showBackgroundImgS", 
    "as_showWaitingS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_hideWaitingS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WaitingViewMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_showBackgroundImgS

- Kind: method
- Signature: (self, img)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "img"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WaitingViewMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_showWaitingS

- Kind: method
- Signature: (self, message, softStart, showBg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WaitingViewMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.framework.WaitingView.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.IWaitingWidget.cancelCallback (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.IWaitingWidget.hideWaiting (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.IWaitingWidget.setBackgroundImage (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.IWaitingWidget.setCallback (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.IWaitingWidget.showWaiting (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.WaitingView.WaitingViewMeta — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingViewMeta — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_showBackgroundImgS (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingViewMeta — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_showWaitingS (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.framework.WaitingView.WaitingView — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingView.cancelCallback (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingView.destroy (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingView.handleKeyUpEvent (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingView.hideWaiting (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingView.setBackgroundImage (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingView.setCallback (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView — DECLARES_METHOD → gui.Scaleform.framework.WaitingView.WaitingView.showWaiting (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView — INHERITS → gui.Scaleform.daapi.view.meta.WaitingViewMeta.WaitingViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.WaitingView.WaitingView — INHERITS → skeletons.gui.app_loader.IWaitingWidget (Runtime class __bases__)
- gui.Scaleform.framework.WaitingView — IMPORTS → Keys (Runtime module namespace reference)
- gui.Scaleform.framework.WaitingView — IMPORTS → gui.InputHandler (Runtime module namespace reference)
- gui.Scaleform.framework.WaitingView — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:41Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 22 relationships.
