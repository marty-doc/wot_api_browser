# VSE runtime API

- Module: VSE
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:20Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### VSE

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Dispatcher", 
    "Plan", 
    "PyBlockAgent", 
    "PyDispatcher", 
    "PyDummyStruct", 
    "PyGenericUDO", 
    "PyProxyDataInputSlot", 
    "PyProxyDataOutputSlot", 
    "PyProxyEventOutputSlot", 
    "engineInited", 
    "moveToDeferredDestroyQueue", 
    "passEventToVisualScript"
  ]
}

### VSE.Dispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "call"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.Dispatcher.call

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

call(self: VSE.PyDispatcher, arg0: BW::ScriptTuple) -> None


Attributes JSON:
{
  "owner_class": "VSE.Dispatcher", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "call(self: VSE.PyDispatcher, arg0: BW::ScriptTuple) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getOptionalOutputParam", 
    "getOutputParam", 
    "isAborted", 
    "isActive", 
    "isLoadCanceled", 
    "isPaused", 
    "load", 
    "pause", 
    "setContext", 
    "setInputParam", 
    "setOptionalInputParam", 
    "start", 
    "stop", 
    "subscribe", 
    "triggerEvent", 
    "unsubscribe"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.Plan.getOptionalOutputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getOptionalOutputParam(self: VSE.Plan, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getOptionalOutputParam(self: VSE.Plan, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.getOutputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getOutputParam(self: VSE.Plan, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getOutputParam(self: VSE.Plan, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.isAborted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isAborted(self: VSE.Plan) -> bool


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isAborted(self: VSE.Plan) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.isActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isActive(self: VSE.Plan) -> bool


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isActive(self: VSE.Plan) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.isLoadCanceled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isLoadCanceled(self: VSE.Plan) -> bool


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isLoadCanceled(self: VSE.Plan) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.isPaused

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPaused(self: VSE.Plan) -> bool


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPaused(self: VSE.Plan) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: VSE.Plan, planName: unicode, key: unicode = None, args: BW::ScriptObject = None, tags: BW::ScriptObject = None, events: BW::ScriptObject = None, loadCallback: BW::ScriptObject = None) -> bool


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load(self: VSE.Plan, planName: unicode, key: unicode = None, args: BW::ScriptObject = None, tags: BW::ScriptObject = None, events: BW::ScriptObject = None, loadCallback: BW::ScriptObject = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: VSE.Plan) -> None


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: VSE.Plan) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.setContext

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setContext(self: VSE.Plan, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setContext(self: VSE.Plan, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.setInputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setInputParam(self: VSE.Plan, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setInputParam(self: VSE.Plan, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.setOptionalInputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOptionalInputParam(self: VSE.Plan, arg0: unicode, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setOptionalInputParam(self: VSE.Plan, arg0: unicode, arg1: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: VSE.Plan, dict: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: VSE.Plan, dict: BW::ScriptObject = None) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: VSE.Plan) -> None


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: VSE.Plan) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

subscribe(self: VSE.Plan, arg0: unicode, arg1: BW::ScriptObject, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "subscribe(self: VSE.Plan, arg0: unicode, arg1: BW::ScriptObject, arg2: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.triggerEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

triggerEvent(self: VSE.Plan, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "triggerEvent(self: VSE.Plan, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.Plan.unsubscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unsubscribe(self: VSE.Plan, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "VSE.Plan", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unsubscribe(self: VSE.Plan, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "blockId", 
    "getInitParams", 
    "getSlots", 
    "makeDataInputSlot", 
    "makeDataOutputSlot", 
    "makeEventInputSlot", 
    "makeEventOutputSlot", 
    "planName", 
    "writeLog"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.PyBlockAgent.blockId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

blockId(self: VSE.PyBlockAgent) -> unicode


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "blockId(self: VSE.PyBlockAgent) -> unicode\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent.getInitParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getInitParams(self: VSE.PyBlockAgent) -> object


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getInitParams(self: VSE.PyBlockAgent) -> object\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent.getSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSlots(self: VSE.PyBlockAgent) -> object


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSlots(self: VSE.PyBlockAgent) -> object\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent.makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

makeDataInputSlot(self: VSE.PyBlockAgent, name: unicode, slotTypeName: unicode, editorType: int = -1) -> VSE.PyProxyDataInputSlot


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "makeDataInputSlot(self: VSE.PyBlockAgent, name: unicode, slotTypeName: unicode, editorType: int = -1) -> VSE.PyProxyDataInputSlot\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent.makeDataOutputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

makeDataOutputSlot(self: VSE.PyBlockAgent, arg0: unicode, arg1: unicode, arg2: object) -> VSE.PyProxyDataOutputSlot


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "makeDataOutputSlot(self: VSE.PyBlockAgent, arg0: unicode, arg1: unicode, arg2: object) -> VSE.PyProxyDataOutputSlot\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent.makeEventInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

makeEventInputSlot(self: VSE.PyBlockAgent, arg0: unicode, arg1: function) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "makeEventInputSlot(self: VSE.PyBlockAgent, arg0: unicode, arg1: function) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent.makeEventOutputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

makeEventOutputSlot(self: VSE.PyBlockAgent, arg0: unicode) -> VSE.PyProxyEventOutputSlot


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "makeEventOutputSlot(self: VSE.PyBlockAgent, arg0: unicode) -> VSE.PyProxyEventOutputSlot\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent.planName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

planName(self: VSE.PyBlockAgent) -> unicode


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "planName(self: VSE.PyBlockAgent) -> unicode\n", 
    "kind": "native_callable"
  }
}

### VSE.PyBlockAgent.writeLog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeLog(self: VSE.PyBlockAgent, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyBlockAgent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeLog(self: VSE.PyBlockAgent, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "call"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.PyDispatcher.call

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

call(self: VSE.PyDispatcher, arg0: BW::ScriptTuple) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyDispatcher", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "call(self: VSE.PyDispatcher, arg0: BW::ScriptTuple) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyDummyStruct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.PyGenericUDO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "direction", 
    "guid", 
    "pitch", 
    "position", 
    "roll", 
    "yaw"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.PyGenericUDO.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSE.PyGenericUDO"
}

### VSE.PyGenericUDO.guid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSE.PyGenericUDO"
}

### VSE.PyGenericUDO.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSE.PyGenericUDO"
}

### VSE.PyGenericUDO.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSE.PyGenericUDO"
}

### VSE.PyGenericUDO.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSE.PyGenericUDO"
}

### VSE.PyGenericUDO.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSE.PyGenericUDO"
}

### VSE.PyProxyDataInputSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "enable", 
    "getValue", 
    "hasValue", 
    "isConstExpr", 
    "isConstValue", 
    "name", 
    "setDefaultValue", 
    "setEditorData"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.PyProxyDataInputSlot.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: VSE.PyProxyDataInputSlot, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataInputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: VSE.PyProxyDataInputSlot, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataInputSlot.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: VSE.PyProxyDataInputSlot) -> object


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataInputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: VSE.PyProxyDataInputSlot) -> object\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataInputSlot.hasValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasValue(self: VSE.PyProxyDataInputSlot) -> bool


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataInputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hasValue(self: VSE.PyProxyDataInputSlot) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataInputSlot.isConstExpr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isConstExpr(self: VSE.PyProxyDataInputSlot) -> bool


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataInputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isConstExpr(self: VSE.PyProxyDataInputSlot) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataInputSlot.isConstValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isConstValue(self: VSE.PyProxyDataInputSlot) -> bool


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataInputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isConstValue(self: VSE.PyProxyDataInputSlot) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataInputSlot.name

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

name(self: VSE.PyProxyDataInputSlot) -> unicode


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataInputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "name(self: VSE.PyProxyDataInputSlot) -> unicode\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataInputSlot.setDefaultValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDefaultValue(self: VSE.PyProxyDataInputSlot, arg0: object) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataInputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDefaultValue(self: VSE.PyProxyDataInputSlot, arg0: object) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataInputSlot.setEditorData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEditorData(self: VSE.PyProxyDataInputSlot, arg0: object) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataInputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEditorData(self: VSE.PyProxyDataInputSlot, arg0: object) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataOutputSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "enable", 
    "setValue"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.PyProxyDataOutputSlot.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: VSE.PyProxyDataOutputSlot, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataOutputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: VSE.PyProxyDataOutputSlot, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyDataOutputSlot.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: VSE.PyProxyDataOutputSlot, arg0: object) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyProxyDataOutputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: VSE.PyProxyDataOutputSlot, arg0: object) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyEventOutputSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "call", 
    "enable", 
    "setEditorData"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VSE.PyProxyEventOutputSlot.call

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

call(self: VSE.PyProxyEventOutputSlot) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyProxyEventOutputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "call(self: VSE.PyProxyEventOutputSlot) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyEventOutputSlot.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: VSE.PyProxyEventOutputSlot, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyProxyEventOutputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: VSE.PyProxyEventOutputSlot, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.PyProxyEventOutputSlot.setEditorData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEditorData(self: VSE.PyProxyEventOutputSlot, arg0: object) -> None


Attributes JSON:
{
  "owner_class": "VSE.PyProxyEventOutputSlot", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEditorData(self: VSE.PyProxyEventOutputSlot, arg0: object) -> None\n", 
    "kind": "native_callable"
  }
}

### VSE.engineInited

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### VSE.moveToDeferredDestroyQueue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

moveToDeferredDestroyQueue(arg0: int, arg1: int, arg2: object) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "moveToDeferredDestroyQueue(arg0: int, arg1: int, arg2: object) -> bool\n", 
    "kind": "native_callable"
  }
}

### VSE.passEventToVisualScript

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

passEventToVisualScript(arg0: unicode, arg1: object, arg2: unicode, arg3: unicode) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "passEventToVisualScript(arg0: unicode, arg1: object, arg2: unicode, arg3: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VSE.Dispatcher — DECLARES_METHOD → VSE.Dispatcher.call (Runtime class dictionary)
- VSE.Dispatcher — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.getOptionalOutputParam (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.getOutputParam (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.isAborted (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.isActive (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.isLoadCanceled (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.isPaused (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.load (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.pause (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.setContext (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.setInputParam (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.setOptionalInputParam (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.start (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.stop (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.subscribe (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.triggerEvent (Runtime class dictionary)
- VSE.Plan — DECLARES_METHOD → VSE.Plan.unsubscribe (Runtime class dictionary)
- VSE.Plan — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.blockId (Runtime class dictionary)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.getInitParams (Runtime class dictionary)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.getSlots (Runtime class dictionary)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.makeDataInputSlot (Runtime class dictionary)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.makeDataOutputSlot (Runtime class dictionary)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.makeEventInputSlot (Runtime class dictionary)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.makeEventOutputSlot (Runtime class dictionary)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.planName (Runtime class dictionary)
- VSE.PyBlockAgent — DECLARES_METHOD → VSE.PyBlockAgent.writeLog (Runtime class dictionary)
- VSE.PyBlockAgent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VSE.PyDispatcher — DECLARES_METHOD → VSE.PyDispatcher.call (Runtime class dictionary)
- VSE.PyDispatcher — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VSE.PyDummyStruct — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VSE.PyGenericUDO — DECLARES_PROPERTY → VSE.PyGenericUDO.direction (Runtime property descriptor)
- VSE.PyGenericUDO — DECLARES_PROPERTY → VSE.PyGenericUDO.guid (Runtime property descriptor)
- VSE.PyGenericUDO — DECLARES_PROPERTY → VSE.PyGenericUDO.pitch (Runtime property descriptor)
- VSE.PyGenericUDO — DECLARES_PROPERTY → VSE.PyGenericUDO.position (Runtime property descriptor)
- VSE.PyGenericUDO — DECLARES_PROPERTY → VSE.PyGenericUDO.roll (Runtime property descriptor)
- VSE.PyGenericUDO — DECLARES_PROPERTY → VSE.PyGenericUDO.yaw (Runtime property descriptor)
- VSE.PyGenericUDO — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VSE.PyProxyDataInputSlot — DECLARES_METHOD → VSE.PyProxyDataInputSlot.enable (Runtime class dictionary)
- VSE.PyProxyDataInputSlot — DECLARES_METHOD → VSE.PyProxyDataInputSlot.getValue (Runtime class dictionary)
- VSE.PyProxyDataInputSlot — DECLARES_METHOD → VSE.PyProxyDataInputSlot.hasValue (Runtime class dictionary)
- VSE.PyProxyDataInputSlot — DECLARES_METHOD → VSE.PyProxyDataInputSlot.isConstExpr (Runtime class dictionary)
- VSE.PyProxyDataInputSlot — DECLARES_METHOD → VSE.PyProxyDataInputSlot.isConstValue (Runtime class dictionary)
- VSE.PyProxyDataInputSlot — DECLARES_METHOD → VSE.PyProxyDataInputSlot.name (Runtime class dictionary)
- VSE.PyProxyDataInputSlot — DECLARES_METHOD → VSE.PyProxyDataInputSlot.setDefaultValue (Runtime class dictionary)
- VSE.PyProxyDataInputSlot — DECLARES_METHOD → VSE.PyProxyDataInputSlot.setEditorData (Runtime class dictionary)
- VSE.PyProxyDataInputSlot — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VSE.PyProxyDataOutputSlot — DECLARES_METHOD → VSE.PyProxyDataOutputSlot.enable (Runtime class dictionary)
- VSE.PyProxyDataOutputSlot — DECLARES_METHOD → VSE.PyProxyDataOutputSlot.setValue (Runtime class dictionary)
- VSE.PyProxyDataOutputSlot — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VSE.PyProxyEventOutputSlot — DECLARES_METHOD → VSE.PyProxyEventOutputSlot.call (Runtime class dictionary)
- VSE.PyProxyEventOutputSlot — DECLARES_METHOD → VSE.PyProxyEventOutputSlot.enable (Runtime class dictionary)
- VSE.PyProxyEventOutputSlot — DECLARES_METHOD → VSE.PyProxyEventOutputSlot.setEditorData (Runtime class dictionary)
- VSE.PyProxyEventOutputSlot — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:20Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 55 relationships.
