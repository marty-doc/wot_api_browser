# gui.impl.gui_decorators runtime API

- Module: gui.impl.gui_decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:03Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.impl.gui_decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "View", 
    "ViewLifeCycleToRegions", 
    "ViewStatus", 
    "_REGION_FORMAT", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "functools", 
    "getargspec", 
    "inspect", 
    "logging", 
    "regions", 
    "trackLifeCycle"
  ]
}

### gui.impl.gui_decorators.View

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

### gui.impl.gui_decorators.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.View", 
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

### gui.impl.gui_decorators.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.ViewLifeCycleToRegions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ViewLifeCycleToRegions__enter", 
    "_ViewLifeCycleToRegions__exit", 
    "_ViewLifeCycleToRegions__trigger", 
    "_ViewLifeCycleToRegions__uniqueName", 
    "_ViewLifeCycleToRegions__viewStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__enter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.ViewLifeCycleToRegions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.ViewLifeCycleToRegions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__trigger

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gui_decorators.ViewLifeCycleToRegions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_decorators.ViewStatus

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

### gui.impl.gui_decorators._REGION_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.gui_decorators._logger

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

### gui.impl.gui_decorators.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.gui_decorators.getargspec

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gui_decorators.trackLifeCycle

- Kind: function
- Signature: (uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 58, 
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

- gui.impl.gui_decorators.ViewLifeCycleToRegions — DECLARES_METHOD → gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__enter (Runtime class dictionary)
- gui.impl.gui_decorators.ViewLifeCycleToRegions — DECLARES_METHOD → gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__exit (Runtime class dictionary)
- gui.impl.gui_decorators.ViewLifeCycleToRegions — DECLARES_METHOD → gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__trigger (Runtime class dictionary)
- gui.impl.gui_decorators.ViewLifeCycleToRegions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gui_decorators.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._cFini (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._cFocusChanged (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._cInit (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._cReady (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._finalize (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._initialize (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._onFocus (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._onHidden (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._onLoaded (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._onLoading (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._onReady (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._onShown (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._swapShowingStates (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View._swapStates (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.addChild (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.canBeClosed (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.checkViewFlags (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.createContextMenu (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.createPopOver (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.createToolTip (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.destroy (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.destroyWindow (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.getChild (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.getChildView (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.getParentView (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.getParentWindow (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.getViewModel (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.getWindow (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.hide (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.load (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.removeChild (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.setChildView (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_METHOD → gui.impl.gui_decorators.View.show (Runtime class dictionary)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.isFocused (Runtime property descriptor)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.layer (Runtime property descriptor)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.layoutID (Runtime property descriptor)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.showingStatus (Runtime property descriptor)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.soundManager (Runtime property descriptor)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.uniqueID (Runtime property descriptor)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.viewFlags (Runtime property descriptor)
- gui.impl.gui_decorators.View — DECLARES_PROPERTY → gui.impl.gui_decorators.View.viewStatus (Runtime property descriptor)
- gui.impl.gui_decorators.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.gui_decorators.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.gui_decorators — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.gui_decorators — IMPORTS → functools (Runtime module namespace reference)
- gui.impl.gui_decorators — IMPORTS → helpers.uniprof.regions (Runtime module namespace reference)
- gui.impl.gui_decorators — IMPORTS → inspect (Runtime module namespace reference)
- gui.impl.gui_decorators — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:03Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 57 relationships.
