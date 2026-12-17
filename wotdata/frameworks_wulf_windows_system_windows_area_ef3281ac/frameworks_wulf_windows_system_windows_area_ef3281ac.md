# frameworks.wulf.windows_system.windows_area runtime API

- Module: frameworks.wulf.windows_system.windows_area
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:55Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### frameworks.wulf.windows_system.windows_area

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PositionAnchor", 
    "PyObjectEntity", 
    "PyObjectWindowsArea", 
    "Window", 
    "WindowsArea", 
    "absolute_import", 
    "typing"
  ]
}

### frameworks.wulf.windows_system.windows_area.PositionAnchor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOTTOM", 
    "LEFT", 
    "RIGHT", 
    "TOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.windows_system.windows_area.PyObjectEntity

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

### frameworks.wulf.windows_system.windows_area.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity", 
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

### frameworks.wulf.windows_system.windows_area.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity", 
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

### frameworks.wulf.windows_system.windows_area.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity", 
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

### frameworks.wulf.windows_system.windows_area.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity", 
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

### frameworks.wulf.windows_system.windows_area.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity"
}

### frameworks.wulf.windows_system.windows_area.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity", 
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

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addPyWindow", 
    "areaID", 
    "cascadePyWindow", 
    "centerPyWindow", 
    "getFirstPyWindow", 
    "getLastPyWindow", 
    "getNextPyNeighbor", 
    "getPreviousPyNeighbor", 
    "movePyWindow", 
    "removePyWindow"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.addPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.cascadePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cascadePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cascadePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.centerPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

centerPyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "centerPyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getFirstPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getLastPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getLastPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getLastPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getNextPyNeighbor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNextPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getNextPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getPreviousPyNeighbor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPreviousPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPreviousPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.movePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

movePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "movePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.removePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.windows_system.windows_area.Window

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

### frameworks.wulf.windows_system.windows_area.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window", 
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

### frameworks.wulf.windows_system.windows_area.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

### frameworks.wulf.windows_system.windows_area.WindowsArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addWindow", 
    "areaID", 
    "cascade", 
    "center", 
    "getFirstWindow", 
    "getLastWindow", 
    "getNextNeighbor", 
    "getPreviousNeighbor", 
    "move", 
    "removeWindow"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.addWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.cascade

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.center

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.getFirstWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.getLastWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.getNextNeighbor

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.getPreviousNeighbor

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "window", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.windows_system.windows_area.WindowsArea.removeWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/windows_system/windows_area.py", 
    "first_line": 41, 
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

- frameworks.wulf.windows_system.windows_area.PositionAnchor — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.addPyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.cascadePyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.centerPyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getFirstPyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getLastPyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getNextPyNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getPreviousPyNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.movePyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.removePyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.addWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.cascade (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.center (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.getFirstWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.getLastWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.getNextNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.getPreviousNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.move (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.WindowsArea.removeWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.WindowsArea.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.WindowsArea — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._Window__attachToContent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._Window__attachToDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._Window__detachFromContent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._Window__detachFromDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._Window__onContentStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._cFini (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._cFocusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._cInit (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._cPositionChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._cReady (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._cResized (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._cShowingStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._cWindowStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._finalize (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._getDecoratorViewModel (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._initialize (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._onContentReady (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._onContentReleased (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._onDecoratorReady (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._onDecoratorReleased (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._onFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._onHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._onReady (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._onShown (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window._swapShowingStates (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.canBeClosed (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.checkWindowFlags (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.getName (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.hide (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.isHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.isModal (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.load (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.reload (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.resetLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.setContent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.setDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.setLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.setParent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.show (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_METHOD → frameworks.wulf.windows_system.windows_area.Window.tryFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.content (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.globalPosition (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.isFocused (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.isReady (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.modalityFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.position (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.showingStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.size (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.stateFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.typeFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.uniqueID (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.windowFlags (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — DECLARES_PROPERTY → frameworks.wulf.windows_system.windows_area.Window.windowStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:55Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 90 relationships.
