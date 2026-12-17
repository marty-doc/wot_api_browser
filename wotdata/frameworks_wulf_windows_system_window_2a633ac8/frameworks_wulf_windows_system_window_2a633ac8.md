# frameworks.wulf.windows_system.window runtime API

- Module: frameworks.wulf.windows_system.window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:55Z
- Symbols: 168
- Resources: 0

## Runtime symbols

### frameworks.wulf.windows_system.window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Event", 
    "NO_WINDOW_OWNER", 
    "PyObjectEntity", 
    "PyObjectWindow", 
    "PyObjectWindowSettings", 
    "ShowingStatus", 
    "SoftException", 
    "View", 
    "ViewStatus", 
    "Window", 
    "WindowFlags", 
    "WindowSettings", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "getObject", 
    "getProxy", 
    "logging", 
    "typing"
  ]
}

### frameworks.wulf.windows_system.window.NO_WINDOW_OWNER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frameworks.wulf.windows_system.window.PyObjectEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.windows_system.window.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.window.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.window.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.window.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.window.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity"
}

### frameworks.wulf.windows_system.window.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "areaID", 
    "calculateGlobalPosition", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "hide", 
    "isHidden", 
    "isModal", 
    "layer", 
    "load", 
    "parent", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "tryFocus", 
    "uniqueID", 
    "windowFlags", 
    "windowPosition", 
    "windowSize", 
    "windowStatus"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### frameworks.wulf.windows_system.window.PyObjectWindow.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.calculateGlobalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.checkWindowFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

checkWindowFlags(self: _wulf.PyObjectWindow, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "checkWindowFlags(self: _wulf.PyObjectWindow, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hide(self: _wulf.PyObjectWindow, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hide(self: _wulf.PyObjectWindow, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isHidden(self: _wulf.PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isHidden(self: _wulf.PyObjectWindow) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.isModal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isModal(self: _wulf.PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isModal(self: _wulf.PyObjectWindow) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.reload

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reload(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reload(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.resetLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetLayer(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetLayer(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.setContent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setContent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setContent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.setDecorator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDecorator(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDecorator(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.setLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLayer(self: _wulf.PyObjectWindow, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLayer(self: _wulf.PyObjectWindow, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.setParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setParent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

show(self: _wulf.PyObjectWindow, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "show(self: _wulf.PyObjectWindow, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.tryFocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tryFocus(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tryFocus(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.window.PyObjectWindow.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.windowPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.windowSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindow.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "areaID", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.ownerViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

### frameworks.wulf.windows_system.window.ShowingStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HIDDEN", 
    "HIDING", 
    "SHOWING", 
    "SHOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frameworks.wulf.windows_system.window.SoftException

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

### frameworks.wulf.windows_system.window.View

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

### frameworks.wulf.windows_system.window.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.View", 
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

### frameworks.wulf.windows_system.window.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

### frameworks.wulf.windows_system.window.ViewStatus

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

### frameworks.wulf.windows_system.window.Window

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

### frameworks.wulf.windows_system.window.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.Window", 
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

### frameworks.wulf.windows_system.window.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

### frameworks.wulf.windows_system.window.WindowFlags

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

### frameworks.wulf.windows_system.window.WindowSettings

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

### frameworks.wulf.windows_system.window.WindowSettings.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings", 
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

### frameworks.wulf.windows_system.window.WindowSettings.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowSettings.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowSettings.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowSettings.ownerViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowSettings.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

### frameworks.wulf.windows_system.window.WindowStatus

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

### frameworks.wulf.windows_system.window._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### frameworks.wulf.windows_system.window.getObject

- Kind: function
- Signature: (proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "proxy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.window.getProxy

- Kind: function
- Signature: (object_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 2, 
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

- frameworks.wulf.windows_system.window.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindowSettings.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindowSettings.content (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindowSettings.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindowSettings.flags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindowSettings.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindowSettings.name (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindowSettings.ownerViewID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindowSettings.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.checkWindowFlags (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.hide (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.isHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.isModal (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.load (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.reload (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.resetLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.setContent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.setDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.setLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.setParent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.show (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.windows_system.window.PyObjectWindow.tryFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.calculateGlobalPosition (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.content (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.uniqueID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.windowFlags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.windowPosition (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.windowSize (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.PyObjectWindow.windowStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.window.ShowingStatus — INHERITS → enum.Enum (Runtime class __bases__)
- frameworks.wulf.windows_system.window.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- frameworks.wulf.windows_system.window.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._cFini (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._cFocusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._cInit (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._cOnViewEventReceived (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._cReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._cShowingStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._cViewStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._finalize (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._initialize (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._onFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._onHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._onLoaded (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._onLoading (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._onReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._onShown (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._swapShowingStates (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View._swapStates (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.addChild (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.canBeClosed (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.checkViewFlags (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.createContextMenu (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.createPopOver (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.createToolTip (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.destroyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.getChild (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.getChildView (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.getParentView (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.getParentWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.getViewModel (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.getWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.hide (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.load (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.removeChild (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.setChildView (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_METHOD → frameworks.wulf.windows_system.window.View.show (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.isFocused (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.layoutID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.showingStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.soundManager (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.uniqueID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.viewFlags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.View.viewStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.window.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frameworks.wulf.windows_system.window.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_METHOD → frameworks.wulf.windows_system.window.WindowSettings.clear (Runtime class dictionary)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.content (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.flags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.name (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.ownerViewID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.WindowSettings.proxy (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.windows_system.window.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._Window__attachToContent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._Window__attachToDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._Window__detachFromContent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._Window__detachFromDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._Window__onContentStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._cFini (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._cFocusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._cInit (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._cPositionChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._cReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._cResized (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._cShowingStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._cWindowStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._finalize (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._getDecoratorViewModel (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._initialize (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._onContentReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._onContentReleased (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._onDecoratorReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._onDecoratorReleased (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._onFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._onHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._onReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._onShown (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window._swapShowingStates (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.canBeClosed (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.checkWindowFlags (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.getName (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.hide (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.isHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.isModal (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.load (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.reload (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.resetLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.setContent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.setDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.setLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.setParent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.show (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_METHOD → frameworks.wulf.windows_system.window.Window.tryFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.content (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.globalPosition (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.isFocused (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.isReady (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.modalityFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.position (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.showingStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.size (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.stateFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.typeFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.uniqueID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.windowFlags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.window.Window.windowStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.window — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- frameworks.wulf.windows_system.window — IMPORTS → Event (Runtime module namespace reference)
- frameworks.wulf.windows_system.window — IMPORTS → logging (Runtime module namespace reference)
- frameworks.wulf.windows_system.window — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:55Z | runtime_introspection | Read-only REPL inventory: 168 symbols and 168 relationships.
