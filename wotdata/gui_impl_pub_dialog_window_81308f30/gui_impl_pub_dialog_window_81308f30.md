# gui.impl.pub.dialog_window runtime API

- Module: gui.impl.pub.dialog_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:05Z
- Symbols: 237
- Resources: 0

## Runtime symbols

### gui.impl.pub.dialog_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BrokenPromiseError", 
    "CONST_CONTAINER", 
    "CachedBlur", 
    "DialogButtonModel", 
    "DialogButtons", 
    "DialogContent", 
    "DialogDecorator", 
    "DialogFlags", 
    "DialogResult", 
    "DialogViewMixin", 
    "DialogWindow", 
    "DialogWindowModel", 
    "IGuiLoader", 
    "R", 
    "SingleDialogResult", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "Window", 
    "WindowFlags", 
    "WindowSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.pub.dialog_window.AsyncEvent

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

### gui.impl.pub.dialog_window.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent", 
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

### gui.impl.pub.dialog_window.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent", 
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

### gui.impl.pub.dialog_window.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent", 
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

### gui.impl.pub.dialog_window.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent", 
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

### gui.impl.pub.dialog_window.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent", 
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

### gui.impl.pub.dialog_window.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.AsyncEvent", 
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

### gui.impl.pub.dialog_window.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.pub.dialog_window.AsyncScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.AsyncScope.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.AsyncScope", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.AsyncScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.BrokenPromiseError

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

### gui.impl.pub.dialog_window.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur"
}

### gui.impl.pub.dialog_window.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BTN_CANCEL", 
    "BTN_PURCHASE", 
    "BTN_RESEARCH", 
    "BTN_SUBMIT", 
    "_initialize", 
    "getDoSetFocus", 
    "getIcon", 
    "getIconAfterText", 
    "getIsEnabled", 
    "getLabel", 
    "getName", 
    "getRawLabel", 
    "getSoundDown", 
    "getTooltipBody", 
    "getTooltipHeader", 
    "onClicked", 
    "setDoSetFocus", 
    "setIcon", 
    "setIconAfterText", 
    "setIsEnabled", 
    "setLabel", 
    "setName", 
    "setRawLabel", 
    "setSoundDown", 
    "setTooltipBody", 
    "setTooltipHeader"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.dialog_window.DialogButtonModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getDoSetFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getIconAfterText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getRawLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getSoundDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.getTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setDoSetFocus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setIconAfterText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setRawLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setSoundDown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtonModel.setTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogButtonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/dialog_button_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.dialog_window.DialogContent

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
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.dialog_window.DialogDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "balanceContent", 
    "bottomContent"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.dialog_window.DialogDecorator._onLoading

- Kind: method
- Signature: (self, balanceContent, bottomContent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "balanceContent", 
      "bottomContent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogDecorator.balanceContent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogDecorator"
}

### gui.impl.pub.dialog_window.DialogDecorator.bottomContent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogDecorator"
}

### gui.impl.pub.dialog_window.DialogFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TOP_FULLSCREEN_WINDOW", 
    "TOP_WINDOW", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.dialog_window.DialogResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DialogResult(result, data)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "result"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.pub.dialog_window.DialogResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogResult", 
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

### gui.impl.pub.dialog_window.DialogResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DialogResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogResult", 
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

### gui.impl.pub.dialog_window.DialogResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DialogResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogResult", 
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

### gui.impl.pub.dialog_window.DialogResult.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogResult"
}

### gui.impl.pub.dialog_window.DialogResult.result

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogResult"
}

### gui.impl.pub.dialog_window.DialogViewMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DialogViewMixin__event", 
    "_DialogViewMixin__result", 
    "_DialogViewMixin__scope", 
    "_dispose", 
    "_getAdditionalData", 
    "_sendDialogResult", 
    "wait"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.dialog_window.DialogViewMixin._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogViewMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogViewMixin._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogViewMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogViewMixin._sendDialogResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogViewMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogViewMixin.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogViewMixin", 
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

### gui.impl.pub.dialog_window.DialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.pub.dialog_window.DialogWindow._addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "name", 
      "label", 
      "isFocused", 
      "invalidateAll", 
      "isEnabled", 
      "soundDown", 
      "rawLabel", 
      "tooltipHeader", 
      "tooltipBody"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False", 
      "False", 
      "True", 
      "", 
      "", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._getButton

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._onButtonClick

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._removeAllButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._setAnimationHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._setButtonEnabled

- Kind: method
- Signature: (self, buttonName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buttonName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._setIconHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._setPreset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow._setShowSoundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindow.bottomContentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow.contentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow"
}

### gui.impl.pub.dialog_window.DialogWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindow", 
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

### gui.impl.pub.dialog_window.DialogWindowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "buttons", 
    "getAnimationHighlight", 
    "getBackgroundImage", 
    "getButtonsType", 
    "getFormattedTitle", 
    "getHasBalance", 
    "getHasBottomContent", 
    "getIcon", 
    "getIconHighlight", 
    "getIsTitleFmtArgsNamed", 
    "getPreset", 
    "getShowSoundId", 
    "getTitle", 
    "getTitleArgs", 
    "getTitleFmtArgs", 
    "onBtnClicked", 
    "onClosed", 
    "setAnimationHighlight", 
    "setBackgroundImage", 
    "setFormattedTitle", 
    "setHasBalance", 
    "setHasBottomContent", 
    "setIcon", 
    "setIconHighlight", 
    "setIsTitleFmtArgsNamed", 
    "setPreset", 
    "setShowSoundId", 
    "setTitle", 
    "setTitleArgs", 
    "setTitleFmtArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.dialog_window.DialogWindowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.buttons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel"
}

### gui.impl.pub.dialog_window.DialogWindowModel.getAnimationHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getButtonsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getFormattedTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getHasBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getHasBottomContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getIconHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getIsTitleFmtArgsNamed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getShowSoundId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getTitleArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.getTitleFmtArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setAnimationHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setFormattedTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setHasBalance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setHasBottomContent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setIconHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setIsTitleFmtArgsNamed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setPreset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setShowSoundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setTitleArgs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.DialogWindowModel.setTitleFmtArgs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.DialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_window_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.IGuiLoader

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

### gui.impl.pub.dialog_window.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader", 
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

### gui.impl.pub.dialog_window.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader", 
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

### gui.impl.pub.dialog_window.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.IGuiLoader"
}

### gui.impl.pub.dialog_window.SingleDialogResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SingleDialogResult(busy, result)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "busy", 
    "result"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.pub.dialog_window.SingleDialogResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult", 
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

### gui.impl.pub.dialog_window.SingleDialogResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SingleDialogResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult", 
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

### gui.impl.pub.dialog_window.SingleDialogResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SingleDialogResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult", 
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

### gui.impl.pub.dialog_window.SingleDialogResult.busy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult"
}

### gui.impl.pub.dialog_window.SingleDialogResult.result

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.SingleDialogResult"
}

### gui.impl.pub.dialog_window.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.dialog_window.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.dialog_window.ViewImpl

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

### gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewImpl", 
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

### gui.impl.pub.dialog_window.ViewSettings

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

### gui.impl.pub.dialog_window.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings", 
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

### gui.impl.pub.dialog_window.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.ViewSettings"
}

### gui.impl.pub.dialog_window.Window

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

### gui.impl.pub.dialog_window.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.Window", 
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

### gui.impl.pub.dialog_window.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.Window"
}

### gui.impl.pub.dialog_window.WindowFlags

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

### gui.impl.pub.dialog_window.WindowSettings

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

### gui.impl.pub.dialog_window.WindowSettings.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings", 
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

### gui.impl.pub.dialog_window.WindowSettings.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.ownerViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window.WindowSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.dialog_window.WindowSettings"
}

### gui.impl.pub.dialog_window._logger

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

### gui.impl.pub.dialog_window.namedtuple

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

### gui.impl.pub.dialog_window.wg_async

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

### gui.impl.pub.dialog_window.wg_await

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

- gui.impl.pub.dialog_window.AsyncEvent — DECLARES_METHOD → gui.impl.pub.dialog_window.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent — DECLARES_METHOD → gui.impl.pub.dialog_window.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent — DECLARES_METHOD → gui.impl.pub.dialog_window.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent — DECLARES_METHOD → gui.impl.pub.dialog_window.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent — DECLARES_METHOD → gui.impl.pub.dialog_window.AsyncEvent.set (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent — DECLARES_METHOD → gui.impl.pub.dialog_window.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.pub.dialog_window.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.pub.dialog_window.AsyncScope — DECLARES_METHOD → gui.impl.pub.dialog_window.AsyncScope.destroy (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncScope — DECLARES_METHOD → gui.impl.pub.dialog_window.AsyncScope.registerObject (Runtime class dictionary)
- gui.impl.pub.dialog_window.AsyncScope — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.pub.dialog_window.CONST_CONTAINER — DECLARES_METHOD → gui.impl.pub.dialog_window.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER — DECLARES_METHOD → gui.impl.pub.dialog_window.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER — DECLARES_METHOD → gui.impl.pub.dialog_window.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER — DECLARES_METHOD → gui.impl.pub.dialog_window.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER — DECLARES_METHOD → gui.impl.pub.dialog_window.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER — DECLARES_METHOD → gui.impl.pub.dialog_window.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.pub.dialog_window.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_METHOD → gui.impl.pub.dialog_window.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_METHOD → gui.impl.pub.dialog_window.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_METHOD → gui.impl.pub.dialog_window.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_METHOD → gui.impl.pub.dialog_window.CachedBlur.disable (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_METHOD → gui.impl.pub.dialog_window.CachedBlur.enable (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_METHOD → gui.impl.pub.dialog_window.CachedBlur.fini (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_METHOD → gui.impl.pub.dialog_window.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_PROPERTY → gui.impl.pub.dialog_window.CachedBlur.config (Runtime property descriptor)
- gui.impl.pub.dialog_window.CachedBlur — DECLARES_PROPERTY → gui.impl.pub.dialog_window.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.pub.dialog_window.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel._initialize (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getDoSetFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getIcon (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getIconAfterText (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getIsEnabled (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getLabel (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getName (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getRawLabel (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getSoundDown (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getTooltipBody (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.getTooltipHeader (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setDoSetFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setIcon (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setIconAfterText (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setIsEnabled (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setLabel (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setName (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setRawLabel (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setSoundDown (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setTooltipBody (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogButtonModel.setTooltipHeader (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogButtonModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogDecorator — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogDecorator._onLoading (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogDecorator — DECLARES_PROPERTY → gui.impl.pub.dialog_window.DialogDecorator.balanceContent (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogDecorator — DECLARES_PROPERTY → gui.impl.pub.dialog_window.DialogDecorator.bottomContent (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogDecorator — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogResult — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogResult._asdict (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogResult — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogResult._make (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogResult — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogResult._replace (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogResult — DECLARES_PROPERTY → gui.impl.pub.dialog_window.DialogResult.data (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogResult — DECLARES_PROPERTY → gui.impl.pub.dialog_window.DialogResult.result (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogViewMixin — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogViewMixin._dispose (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogViewMixin — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogViewMixin._getAdditionalData (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogViewMixin — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogViewMixin._sendDialogResult (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogViewMixin — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogViewMixin.wait (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogViewMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel._initialize (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getAnimationHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getButtonsType (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getFormattedTitle (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getHasBalance (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getHasBottomContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getIcon (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getIconHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getIsTitleFmtArgsNamed (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getPreset (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getShowSoundId (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getTitle (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getTitleArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.getTitleFmtArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setAnimationHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setFormattedTitle (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setHasBalance (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setHasBottomContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setIcon (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setIconHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setIsTitleFmtArgsNamed (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setPreset (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setShowSoundId (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setTitle (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setTitleArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindowModel.setTitleFmtArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindowModel — DECLARES_PROPERTY → gui.impl.pub.dialog_window.DialogWindowModel.buttons (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogWindowModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.dialog_window.DialogWindow.wait (Runtime class dictionary)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_PROPERTY → gui.impl.pub.dialog_window.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_PROPERTY → gui.impl.pub.dialog_window.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogWindow — DECLARES_PROPERTY → gui.impl.pub.dialog_window.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.pub.dialog_window.DialogWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_METHOD → gui.impl.pub.dialog_window.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_METHOD → gui.impl.pub.dialog_window.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.dialog_window.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.dialog_window.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.SingleDialogResult — DECLARES_METHOD → gui.impl.pub.dialog_window.SingleDialogResult._asdict (Runtime class dictionary)
- gui.impl.pub.dialog_window.SingleDialogResult — DECLARES_METHOD → gui.impl.pub.dialog_window.SingleDialogResult._make (Runtime class dictionary)
- gui.impl.pub.dialog_window.SingleDialogResult — DECLARES_METHOD → gui.impl.pub.dialog_window.SingleDialogResult._replace (Runtime class dictionary)
- gui.impl.pub.dialog_window.SingleDialogResult — DECLARES_PROPERTY → gui.impl.pub.dialog_window.SingleDialogResult.busy (Runtime property descriptor)
- gui.impl.pub.dialog_window.SingleDialogResult — DECLARES_PROPERTY → gui.impl.pub.dialog_window.SingleDialogResult.result (Runtime property descriptor)
- gui.impl.pub.dialog_window.SingleDialogResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewFlags — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.dialog_window.ViewSettings — DECLARES_METHOD → gui.impl.pub.dialog_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.dialog_window.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.dialog_window.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_METHOD → gui.impl.pub.dialog_window.WindowSettings.clear (Runtime class dictionary)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.areaID (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.content (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.decorator (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.flags (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.layer (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.name (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.parent (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — DECLARES_PROPERTY → gui.impl.pub.dialog_window.WindowSettings.proxy (Runtime property descriptor)
- gui.impl.pub.dialog_window.WindowSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._cFini (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._cInit (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._cReady (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._cResized (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._finalize (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._initialize (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._onContentReady (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._onContentReleased (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._onFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._onHidden (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._onReady (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._onShown (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.canBeClosed (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.destroy (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.getName (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.hide (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.isHidden (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.isModal (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.load (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.reload (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.resetLayer (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.setContent (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.setDecorator (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.setLayer (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.setParent (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.show (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_METHOD → gui.impl.pub.dialog_window.Window.tryFocus (Runtime class dictionary)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.content (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.decorator (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.globalPosition (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.isFocused (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.isReady (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.layer (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.modalityFlag (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.parent (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.position (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.showingStatus (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.size (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.stateFlag (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.typeFlag (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.uniqueID (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.windowFlags (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — DECLARES_PROPERTY → gui.impl.pub.dialog_window.Window.windowStatus (Runtime property descriptor)
- gui.impl.pub.dialog_window.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.dialog_window — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.dialog_window — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.dialog_window — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:05Z | runtime_introspection | Read-only REPL inventory: 237 symbols and 237 relationships.
