# frameworks.wulf.view.view runtime API

- Module: frameworks.wulf.view.view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:54Z
- Symbols: 147
- Resources: 0

## Runtime symbols

### frameworks.wulf.view.view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ChildFlags", 
    "Event", 
    "PyObjectEntity", 
    "PyObjectView", 
    "PyObjectViewSettings", 
    "ShowingStatus", 
    "SoftException", 
    "TViewModel", 
    "View", 
    "ViewEvent", 
    "ViewEventType", 
    "ViewFlags", 
    "ViewModel", 
    "ViewSettings", 
    "ViewSoundExtension", 
    "ViewStatus", 
    "_logger", 
    "absolute_import", 
    "getProxy", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

### frameworks.wulf.view.view.ChildFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AUTO_DESTROY", 
    "EMPTY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.view.view.PyObjectEntity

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

### frameworks.wulf.view.view.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity", 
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

### frameworks.wulf.view.view.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity", 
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

### frameworks.wulf.view.view.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity", 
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

### frameworks.wulf.view.view.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity", 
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

### frameworks.wulf.view.view.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity"
}

### frameworks.wulf.view.view.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity", 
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

### frameworks.wulf.view.view.PyObjectView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "addChild", 
    "checkViewFlags", 
    "destroy", 
    "getChild", 
    "getParent", 
    "getParentWindow", 
    "getSubView", 
    "getWindow", 
    "layoutID", 
    "load", 
    "removeChild", 
    "setSubView", 
    "sharedLayoutID", 
    "uniqueID", 
    "viewFlags", 
    "viewModel", 
    "viewStatus"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### frameworks.wulf.view.view.PyObjectView.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addChild(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addChild(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.checkViewFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

checkViewFlags(self: _wulf.PyObjectView, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "checkViewFlags(self: _wulf.PyObjectView, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: _wulf.PyObjectView) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.getChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getChild(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getChild(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.getParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getParent(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getParent(self: _wulf.PyObjectView) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.getParentWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getParentWindow(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getParentWindow(self: _wulf.PyObjectView) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.getSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSubView(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSubView(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.getWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWindow(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getWindow(self: _wulf.PyObjectView) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

### frameworks.wulf.view.view.PyObjectView.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load(self: _wulf.PyObjectView) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeChild(self: _wulf.PyObjectView, arg0: int, arg1: bool) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeChild(self: _wulf.PyObjectView, arg0: int, arg1: bool) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.setSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSubView(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSubView(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.view.PyObjectView.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

### frameworks.wulf.view.view.PyObjectView.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

### frameworks.wulf.view.view.PyObjectView.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

### frameworks.wulf.view.view.PyObjectView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

### frameworks.wulf.view.view.PyObjectView.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

### frameworks.wulf.view.view.PyObjectViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "flags", 
    "layoutID", 
    "model", 
    "sharedLayoutID"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frameworks.wulf.view.view.PyObjectViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.PyObjectViewSettings"
}

### frameworks.wulf.view.view.PyObjectViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.PyObjectViewSettings"
}

### frameworks.wulf.view.view.PyObjectViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.PyObjectViewSettings"
}

### frameworks.wulf.view.view.PyObjectViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.PyObjectViewSettings"
}

### frameworks.wulf.view.view.ShowingStatus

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

### frameworks.wulf.view.view.SoftException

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

### frameworks.wulf.view.view.View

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

### frameworks.wulf.view.view.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.View", 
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

### frameworks.wulf.view.view.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

### frameworks.wulf.view.view.ViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.view.view.ViewEvent.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

### frameworks.wulf.view.view.ViewEvent.contentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

### frameworks.wulf.view.view.ViewEvent.decoratorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

### frameworks.wulf.view.view.ViewEvent.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

### frameworks.wulf.view.view.ViewEvent.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

### frameworks.wulf.view.view.ViewEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewEvent.hasArgument

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewEvent.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

### frameworks.wulf.view.view.ViewEvent.mouse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

### frameworks.wulf.view.view.ViewEvent.targetViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

### frameworks.wulf.view.view.ViewEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONTEXT_MENU", 
    "DROP_DOWN", 
    "POP_OVER", 
    "TOOLTIP", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.view.view.ViewFlags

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

### frameworks.wulf.view.view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewFlags", 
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

### frameworks.wulf.view.view.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.view.view.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frameworks.wulf.view.view.ViewSettings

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

### frameworks.wulf.view.view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewSettings", 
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

### frameworks.wulf.view.view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

### frameworks.wulf.view.view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

### frameworks.wulf.view.view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

### frameworks.wulf.view.view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

### frameworks.wulf.view.view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

### frameworks.wulf.view.view.ViewSoundExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.view.view.ViewSoundExtension.destroySoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewSoundExtension.initSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewSoundExtension.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewSoundExtension"
}

### frameworks.wulf.view.view.ViewSoundExtension.startSoundSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view.ViewStatus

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

### frameworks.wulf.view.view._logger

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

### frameworks.wulf.view.view.getProxy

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

- frameworks.wulf.view.view.ChildFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.view.view.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view.PyObjectViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectViewSettings.flags (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectViewSettings.layoutID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectViewSettings.model (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectViewSettings.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectViewSettings — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.addChild (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.checkViewFlags (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.destroy (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.getChild (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.getParent (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.getParentWindow (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.getSubView (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.getWindow (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.load (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.removeChild (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_METHOD → frameworks.wulf.view.view.PyObjectView.setSubView (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectView.layoutID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectView.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectView.uniqueID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectView.viewFlags (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectView.viewModel (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.view.view.PyObjectView.viewStatus (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.view.ShowingStatus — INHERITS → enum.Enum (Runtime class __bases__)
- frameworks.wulf.view.view.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- frameworks.wulf.view.view.ViewEventType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.view.view.ViewEvent — DECLARES_METHOD → frameworks.wulf.view.view.ViewEvent.getArgument (Runtime class dictionary)
- frameworks.wulf.view.view.ViewEvent — DECLARES_METHOD → frameworks.wulf.view.view.ViewEvent.hasArgument (Runtime class dictionary)
- frameworks.wulf.view.view.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewEvent.bbox (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewEvent.contentID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewEvent.decoratorID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewEvent.direction (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewEvent.eventType (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewEvent.isOn (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewEvent.mouse (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewEvent.targetViewID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view.ViewFlags — DECLARES_METHOD → frameworks.wulf.view.view.ViewFlags.getViewType (Runtime class dictionary)
- frameworks.wulf.view.view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addArrayProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addBoolProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addCommand (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addMapProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addNumberProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addRealProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addResourceProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addStringProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addViewModelProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._addViewProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getArray (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getBool (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getMap (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getNumber (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getReal (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getResource (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getString (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getValue (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getView (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._getViewModel (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._initialize (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setArray (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setBool (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setMap (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setNumber (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setReal (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setResource (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setString (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setValue (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setView (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel._setViewModel (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel.commit (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel.hold (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel.rollback (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — DECLARES_METHOD → frameworks.wulf.view.view.ViewModel.transaction (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view.ViewSettings — DECLARES_METHOD → frameworks.wulf.view.view.ViewSettings.clear (Runtime class dictionary)
- frameworks.wulf.view.view.ViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewSettings.flags (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewSettings.layoutID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewSettings.model (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewSettings.proxy (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frameworks.wulf.view.view.ViewSoundExtension — DECLARES_METHOD → frameworks.wulf.view.view.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- frameworks.wulf.view.view.ViewSoundExtension — DECLARES_METHOD → frameworks.wulf.view.view.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- frameworks.wulf.view.view.ViewSoundExtension — DECLARES_METHOD → frameworks.wulf.view.view.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- frameworks.wulf.view.view.ViewSoundExtension — DECLARES_PROPERTY → frameworks.wulf.view.view.ViewSoundExtension.soundManager (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSoundExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._cFini (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._cFocusChanged (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._cInit (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._cOnViewEventReceived (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._cReady (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._cShowingStatusChanged (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._cViewStatusChanged (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._finalize (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._initialize (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._onFocus (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._onHidden (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._onLoaded (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._onLoading (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._onReady (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._onShown (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._swapShowingStates (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View._swapStates (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.addChild (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.canBeClosed (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.checkViewFlags (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.createContextMenu (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.createPopOver (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.createToolTip (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.destroy (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.destroyWindow (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.getChild (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.getChildView (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.getParentView (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.getParentWindow (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.getViewModel (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.getWindow (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.hide (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.load (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.removeChild (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.setChildView (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_METHOD → frameworks.wulf.view.view.View.show (Runtime class dictionary)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.isFocused (Runtime property descriptor)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.layer (Runtime property descriptor)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.layoutID (Runtime property descriptor)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.showingStatus (Runtime property descriptor)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.soundManager (Runtime property descriptor)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.uniqueID (Runtime property descriptor)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.viewFlags (Runtime property descriptor)
- frameworks.wulf.view.view.View — DECLARES_PROPERTY → frameworks.wulf.view.view.View.viewStatus (Runtime property descriptor)
- frameworks.wulf.view.view.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.view.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frameworks.wulf.view.view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- frameworks.wulf.view.view — IMPORTS → Event (Runtime module namespace reference)
- frameworks.wulf.view.view — IMPORTS → logging (Runtime module namespace reference)
- frameworks.wulf.view.view — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- frameworks.wulf.view.view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:54Z | runtime_introspection | Read-only REPL inventory: 147 symbols and 150 relationships.
