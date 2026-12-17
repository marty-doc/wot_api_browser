# _Scaleform runtime API

- Module: _Scaleform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:49Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### _Scaleform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MovieDef", 
    "MovieView", 
    "PyGFxDisplayInfo", 
    "PyGFxDisplayObject", 
    "PyGFxValue"
  ]
}

### _Scaleform.MovieDef

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createInstance"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _Scaleform.MovieDef.createInstance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createInstance(self: _Scaleform.MovieDef, initFirstFrame: bool = True) -> BW::ScaleformBW::PyMovieView


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieDef", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createInstance(self: _Scaleform.MovieDef, initFirstFrame: bool = True) -> BW::ScaleformBW::PyMovieView\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "backgroundAlpha", 
    "gotoFrame", 
    "gotoLabeledFrame", 
    "handleKeyEvent", 
    "handleMouseButtonEvent", 
    "handleMouseEvent", 
    "invoke", 
    "movieUid", 
    "printObjectsReport", 
    "restart", 
    "scaleMode", 
    "setExternalInterfaceCallback", 
    "setFocused", 
    "setPause", 
    "userData", 
    "visible"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _Scaleform.MovieView.backgroundAlpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.MovieView"
}

### _Scaleform.MovieView.gotoFrame

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gotoFrame(self: _Scaleform.MovieView, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "gotoFrame(self: _Scaleform.MovieView, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.gotoLabeledFrame

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gotoLabeledFrame(self: _Scaleform.MovieView, arg0: unicode, arg1: int) -> bool


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "gotoLabeledFrame(self: _Scaleform.MovieView, arg0: unicode, arg1: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleKeyEvent(self: _Scaleform.MovieView, arg0: BW::KeyEvent) -> bool


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleKeyEvent(self: _Scaleform.MovieView, arg0: BW::KeyEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.handleMouseButtonEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMouseButtonEvent(self: _Scaleform.MovieView, arg0: BW::KeyEvent) -> bool


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMouseButtonEvent(self: _Scaleform.MovieView, arg0: BW::KeyEvent) -> bool\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.handleMouseEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMouseEvent(self: _Scaleform.MovieView, arg0: BW::MouseEvent, arg1: bool) -> bool


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMouseEvent(self: _Scaleform.MovieView, arg0: BW::MouseEvent, arg1: bool) -> bool\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invoke(self: _Scaleform.MovieView, *args) -> object


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invoke(self: _Scaleform.MovieView, *args) -> object\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.movieUid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_Scaleform.MovieView"
}

### _Scaleform.MovieView.printObjectsReport

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

printObjectsReport(self: _Scaleform.MovieView, arg0: bool, arg1: int, arg2: unicode) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "printObjectsReport(self: _Scaleform.MovieView, arg0: bool, arg1: int, arg2: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.restart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

restart(self: _Scaleform.MovieView) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "restart(self: _Scaleform.MovieView) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.scaleMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.MovieView"
}

### _Scaleform.MovieView.setExternalInterfaceCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setExternalInterfaceCallback(self: _Scaleform.MovieView, arg0: function) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setExternalInterfaceCallback(self: _Scaleform.MovieView, arg0: function) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.setFocused

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setFocused(self: _Scaleform.MovieView, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setFocused(self: _Scaleform.MovieView, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.setPause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPause(self: _Scaleform.MovieView, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.MovieView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPause(self: _Scaleform.MovieView, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.MovieView.userData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.MovieView"
}

### _Scaleform.MovieView.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.MovieView"
}

### _Scaleform.PyGFxDisplayInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "FOV", 
    "alpha", 
    "clear", 
    "edgeAAMode", 
    "position", 
    "position3D", 
    "projectionMatrix3D", 
    "rotationDegrees", 
    "scale", 
    "scale3D", 
    "viewMatrix3D", 
    "visible", 
    "x", 
    "xRotation", 
    "xScale", 
    "y", 
    "yRotation", 
    "yScale", 
    "z", 
    "zScale"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _Scaleform.PyGFxDisplayInfo.FOV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.alpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: _Scaleform.PyGFxDisplayInfo) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.PyGFxDisplayInfo", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: _Scaleform.PyGFxDisplayInfo) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.PyGFxDisplayInfo.edgeAAMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.position3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.projectionMatrix3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.rotationDegrees

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.scale3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.viewMatrix3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.xRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.xScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.yRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.yScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayInfo.zScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayInfo"
}

### _Scaleform.PyGFxDisplayObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "displayMatrix", 
    "getDisplayInfo", 
    "matrix3D", 
    "setDisplayInfo", 
    "text", 
    "textHTML", 
    "textHTMLUnicode", 
    "textUnicode", 
    "worldMatrix"
  ], 
  "bases": [
    "_Scaleform.PyGFxValue"
  ]
}

### _Scaleform.PyGFxDisplayObject.displayMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayObject"
}

### _Scaleform.PyGFxDisplayObject.getDisplayInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDisplayInfo(self: _Scaleform.PyGFxDisplayObject) -> BW::ScaleformBW::PyGFxDisplayInfo


Attributes JSON:
{
  "owner_class": "_Scaleform.PyGFxDisplayObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDisplayInfo(self: _Scaleform.PyGFxDisplayObject) -> BW::ScaleformBW::PyGFxDisplayInfo\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.PyGFxDisplayObject.matrix3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayObject"
}

### _Scaleform.PyGFxDisplayObject.setDisplayInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDisplayInfo(self: _Scaleform.PyGFxDisplayObject, arg0: BW::ScaleformBW::PyGFxDisplayInfo) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.PyGFxDisplayObject", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDisplayInfo(self: _Scaleform.PyGFxDisplayObject, arg0: BW::ScaleformBW::PyGFxDisplayInfo) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.PyGFxDisplayObject.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayObject"
}

### _Scaleform.PyGFxDisplayObject.textHTML

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayObject"
}

### _Scaleform.PyGFxDisplayObject.textHTMLUnicode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayObject"
}

### _Scaleform.PyGFxDisplayObject.textUnicode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_Scaleform.PyGFxDisplayObject"
}

### _Scaleform.PyGFxDisplayObject.worldMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_Scaleform.PyGFxDisplayObject"
}

### _Scaleform.PyGFxValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "children", 
    "fromDict", 
    "isDisplayObject", 
    "isObjectOrMethod", 
    "name", 
    "resync", 
    "resyncSelf", 
    "toDict"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _Scaleform.PyGFxValue.children

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_Scaleform.PyGFxValue"
}

### _Scaleform.PyGFxValue.fromDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

fromDict(self: _Scaleform.PyGFxValue, arg0: BW::ScriptDict) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.PyGFxValue", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "fromDict(self: _Scaleform.PyGFxValue, arg0: BW::ScriptDict) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.PyGFxValue.isDisplayObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_Scaleform.PyGFxValue"
}

### _Scaleform.PyGFxValue.isObjectOrMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_Scaleform.PyGFxValue"
}

### _Scaleform.PyGFxValue.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_Scaleform.PyGFxValue"
}

### _Scaleform.PyGFxValue.resync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resync(self: _Scaleform.PyGFxValue) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.PyGFxValue", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resync(self: _Scaleform.PyGFxValue) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.PyGFxValue.resyncSelf

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resyncSelf(self: _Scaleform.PyGFxValue) -> None


Attributes JSON:
{
  "owner_class": "_Scaleform.PyGFxValue", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resyncSelf(self: _Scaleform.PyGFxValue) -> None\n", 
    "kind": "native_callable"
  }
}

### _Scaleform.PyGFxValue.toDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

toDict(self: _Scaleform.PyGFxValue) -> BW::ScriptDict


Attributes JSON:
{
  "owner_class": "_Scaleform.PyGFxValue", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "toDict(self: _Scaleform.PyGFxValue) -> BW::ScriptDict\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _Scaleform.MovieDef — DECLARES_METHOD → _Scaleform.MovieDef.createInstance (Runtime class dictionary)
- _Scaleform.MovieDef — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.gotoFrame (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.gotoLabeledFrame (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.handleKeyEvent (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.handleMouseButtonEvent (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.handleMouseEvent (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.invoke (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.printObjectsReport (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.restart (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.setExternalInterfaceCallback (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.setFocused (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_METHOD → _Scaleform.MovieView.setPause (Runtime class dictionary)
- _Scaleform.MovieView — DECLARES_PROPERTY → _Scaleform.MovieView.backgroundAlpha (Runtime property descriptor)
- _Scaleform.MovieView — DECLARES_PROPERTY → _Scaleform.MovieView.movieUid (Runtime property descriptor)
- _Scaleform.MovieView — DECLARES_PROPERTY → _Scaleform.MovieView.scaleMode (Runtime property descriptor)
- _Scaleform.MovieView — DECLARES_PROPERTY → _Scaleform.MovieView.userData (Runtime property descriptor)
- _Scaleform.MovieView — DECLARES_PROPERTY → _Scaleform.MovieView.visible (Runtime property descriptor)
- _Scaleform.MovieView — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _Scaleform.PyGFxDisplayInfo — DECLARES_METHOD → _Scaleform.PyGFxDisplayInfo.clear (Runtime class dictionary)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.FOV (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.alpha (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.edgeAAMode (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.position (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.position3D (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.projectionMatrix3D (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.rotationDegrees (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.scale (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.scale3D (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.viewMatrix3D (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.visible (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.x (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.xRotation (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.xScale (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.y (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.yRotation (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.yScale (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.z (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayInfo.zScale (Runtime property descriptor)
- _Scaleform.PyGFxDisplayInfo — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _Scaleform.PyGFxDisplayObject — DECLARES_METHOD → _Scaleform.PyGFxDisplayObject.getDisplayInfo (Runtime class dictionary)
- _Scaleform.PyGFxDisplayObject — DECLARES_METHOD → _Scaleform.PyGFxDisplayObject.setDisplayInfo (Runtime class dictionary)
- _Scaleform.PyGFxDisplayObject — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayObject.displayMatrix (Runtime property descriptor)
- _Scaleform.PyGFxDisplayObject — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayObject.matrix3D (Runtime property descriptor)
- _Scaleform.PyGFxDisplayObject — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayObject.text (Runtime property descriptor)
- _Scaleform.PyGFxDisplayObject — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayObject.textHTML (Runtime property descriptor)
- _Scaleform.PyGFxDisplayObject — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayObject.textHTMLUnicode (Runtime property descriptor)
- _Scaleform.PyGFxDisplayObject — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayObject.textUnicode (Runtime property descriptor)
- _Scaleform.PyGFxDisplayObject — DECLARES_PROPERTY → _Scaleform.PyGFxDisplayObject.worldMatrix (Runtime property descriptor)
- _Scaleform.PyGFxDisplayObject — INHERITS → _Scaleform.PyGFxValue (Runtime class __bases__)
- _Scaleform.PyGFxValue — DECLARES_METHOD → _Scaleform.PyGFxValue.fromDict (Runtime class dictionary)
- _Scaleform.PyGFxValue — DECLARES_METHOD → _Scaleform.PyGFxValue.resync (Runtime class dictionary)
- _Scaleform.PyGFxValue — DECLARES_METHOD → _Scaleform.PyGFxValue.resyncSelf (Runtime class dictionary)
- _Scaleform.PyGFxValue — DECLARES_METHOD → _Scaleform.PyGFxValue.toDict (Runtime class dictionary)
- _Scaleform.PyGFxValue — DECLARES_PROPERTY → _Scaleform.PyGFxValue.children (Runtime property descriptor)
- _Scaleform.PyGFxValue — DECLARES_PROPERTY → _Scaleform.PyGFxValue.isDisplayObject (Runtime property descriptor)
- _Scaleform.PyGFxValue — DECLARES_PROPERTY → _Scaleform.PyGFxValue.isObjectOrMethod (Runtime property descriptor)
- _Scaleform.PyGFxValue — DECLARES_PROPERTY → _Scaleform.PyGFxValue.name (Runtime property descriptor)
- _Scaleform.PyGFxValue — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:49Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 59 relationships.
