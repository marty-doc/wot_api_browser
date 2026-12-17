# _wulf runtime API

- Module: _wulf
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:57Z
- Symbols: 352
- Resources: 0

## Runtime symbols

### _wulf

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "ARRAY", 
    "BOOL", 
    "MAP", 
    "NONE", 
    "NUMBER", 
    "PyGuiApplication", 
    "PyObjectArray", 
    "PyObjectCommand", 
    "PyObjectEntity", 
    "PyObjectFormatters", 
    "PyObjectLayoutManager", 
    "PyObjectMap", 
    "PyObjectMap_NUMBER_ARRAY", 
    "PyObjectMap_NUMBER_BOOL", 
    "PyObjectMap_NUMBER_MAP", 
    "PyObjectMap_NUMBER_NUMBER", 
    "PyObjectMap_NUMBER_REAL", 
    "PyObjectMap_NUMBER_RESOURCE", 
    "PyObjectMap_NUMBER_STRING", 
    "PyObjectMap_NUMBER_VIEW_MODEL", 
    "PyObjectMap_RESOURCE_ARRAY", 
    "PyObjectMap_RESOURCE_BOOL", 
    "PyObjectMap_RESOURCE_MAP", 
    "PyObjectMap_RESOURCE_NUMBER", 
    "PyObjectMap_RESOURCE_REAL", 
    "PyObjectMap_RESOURCE_RESOURCE", 
    "PyObjectMap_RESOURCE_STRING", 
    "PyObjectMap_RESOURCE_VIEW_MODEL", 
    "PyObjectMap_STRING_ARRAY", 
    "PyObjectMap_STRING_BOOL", 
    "PyObjectMap_STRING_MAP", 
    "PyObjectMap_STRING_NUMBER", 
    "PyObjectMap_STRING_REAL", 
    "PyObjectMap_STRING_RESOURCE", 
    "PyObjectMap_STRING_STRING", 
    "PyObjectMap_STRING_VIEW_MODEL", 
    "PyObjectPresentation", 
    "PyObjectResourceManager", 
    "PyObjectTutorial", 
    "PyObjectUILogger", 
    "PyObjectView", 
    "PyObjectViewEvent", 
    "PyObjectViewModel", 
    "PyObjectViewSettings", 
    "PyObjectWindow", 
    "PyObjectWindowSettings", 
    "PyObjectWindowsArea", 
    "PyObjectWindowsManager", 
    "REAL", 
    "RESOURCE", 
    "ResAccessor", 
    "Resource", 
    "STRING", 
    "VIEW_MODEL", 
    "ValueType", 
    "caseMap", 
    "getDateFormat", 
    "getImagePath", 
    "getLayoutPath", 
    "getNumberFormat", 
    "getRealFormat", 
    "getSoundEffectId", 
    "getTimeFormat", 
    "getTranslatedKey", 
    "getTranslatedPluralText", 
    "getTranslatedPluralTextByResId", 
    "getTranslatedText", 
    "getTranslatedTextByResId", 
    "isTranslatedKeyValid", 
    "isTranslatedTextExisted"
  ]
}

### _wulf.PyGuiApplication

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "destroy", 
    "formatters", 
    "initialize", 
    "isInitialized", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "setServerTimeCallback", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _wulf.PyGuiApplication.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyGuiApplication) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyGuiApplication", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: _wulf.PyGuiApplication) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyGuiApplication.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyGuiApplication"
}

### _wulf.PyGuiApplication.initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

initialize(self: _wulf.PyGuiApplication) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyGuiApplication", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "initialize(self: _wulf.PyGuiApplication) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyGuiApplication.isInitialized

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isInitialized(self: _wulf.PyGuiApplication) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyGuiApplication", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isInitialized(self: _wulf.PyGuiApplication) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyGuiApplication.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyGuiApplication"
}

### _wulf.PyGuiApplication.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyGuiApplication"
}

### _wulf.PyGuiApplication.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyGuiApplication"
}

### _wulf.PyGuiApplication.setServerTimeCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setServerTimeCallback(self: _wulf.PyGuiApplication, arg0: Callable[[], float]) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyGuiApplication", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setServerTimeCallback(self: _wulf.PyGuiApplication, arg0: Callable[[], float]) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyGuiApplication.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyGuiApplication"
}

### _wulf.PyGuiApplication.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyGuiApplication"
}

### _wulf.PyGuiApplication.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyGuiApplication"
}

### _wulf.PyObjectArray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getSize", 
    "getValue", 
    "invalidate", 
    "removeValue", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "toString"
  ], 
  "bases": [
    "_wulf.PyObjectPresentation"
  ]
}

### _wulf.PyObjectArray.addArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addArray(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addArray(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.addBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addBool(self: _wulf.PyObjectArray, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addBool(self: _wulf.PyObjectArray, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.addMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addMap(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addMap(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.addNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addNumber(self: _wulf.PyObjectArray, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addNumber(self: _wulf.PyObjectArray, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.addReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addReal(self: _wulf.PyObjectArray, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addReal(self: _wulf.PyObjectArray, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.addResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addResource(self: _wulf.PyObjectArray, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addResource(self: _wulf.PyObjectArray, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.addString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addString(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addString(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.addViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addViewModel(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addViewModel(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: _wulf.PyObjectArray) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: _wulf.PyObjectArray) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.getSize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSize(self: _wulf.PyObjectArray) -> int


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSize(self: _wulf.PyObjectArray) -> int\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectArray, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectArray, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invalidate(self: _wulf.PyObjectArray) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invalidate(self: _wulf.PyObjectArray) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.removeValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeValue(self: _wulf.PyObjectArray, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeValue(self: _wulf.PyObjectArray, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.removeValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeValues(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeValues(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.reserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reserve(self: _wulf.PyObjectArray, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reserve(self: _wulf.PyObjectArray, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.setArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setArray(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setArray(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.setBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBool(self: _wulf.PyObjectArray, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBool(self: _wulf.PyObjectArray, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.setMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMap(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMap(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.setNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setNumber(self: _wulf.PyObjectArray, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setNumber(self: _wulf.PyObjectArray, arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.setReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setReal(self: _wulf.PyObjectArray, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setReal(self: _wulf.PyObjectArray, arg0: int, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.setResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setResource(self: _wulf.PyObjectArray, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setResource(self: _wulf.PyObjectArray, arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.setString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setString(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setString(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.setViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setViewModel(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setViewModel(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectArray.toString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

toString(self: _wulf.PyObjectArray) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectArray", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "toString(self: _wulf.PyObjectArray) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "execute", 
    "name"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### _wulf.PyObjectCommand.execute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

execute(self: _wulf.PyObjectCommand, args: BW::ScriptDict = {}) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectCommand", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "execute(self: _wulf.PyObjectCommand, args: BW::ScriptDict = {}) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectCommand"
}

### _wulf.PyObjectEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bindPyObject", 
    "object", 
    "unbindPyObject"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _wulf.PyObjectEntity.bindPyObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bindPyObject(self: _wulf.PyObjectEntity, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectEntity", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bindPyObject(self: _wulf.PyObjectEntity, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectEntity.object

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectEntity"
}

### _wulf.PyObjectEntity.unbindPyObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unbindPyObject(self: _wulf.PyObjectEntity) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectEntity", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unbindPyObject(self: _wulf.PyObjectEntity) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectFormatters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "caseMap", 
    "getDateFormat", 
    "getNumberFormat", 
    "getRealFormat", 
    "getTimeFormat"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### _wulf.PyObjectFormatters.caseMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

caseMap(self: _wulf.PyObjectFormatters, arg0: unicode, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectFormatters", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "caseMap(self: _wulf.PyObjectFormatters, arg0: unicode, arg1: int) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectFormatters.getDateFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDateFormat(self: _wulf.PyObjectFormatters, arg0: float, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectFormatters", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDateFormat(self: _wulf.PyObjectFormatters, arg0: float, arg1: int) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectFormatters.getNumberFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNumberFormat(self: _wulf.PyObjectFormatters, arg0: int, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectFormatters", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getNumberFormat(self: _wulf.PyObjectFormatters, arg0: int, arg1: int) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectFormatters.getRealFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRealFormat(self: _wulf.PyObjectFormatters, value: float, type: int, fractionLen: int = 2) -> BW::ScriptString


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectFormatters", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getRealFormat(self: _wulf.PyObjectFormatters, value: float, type: int, fractionLen: int = 2) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectFormatters.getTimeFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getTimeFormat(self: _wulf.PyObjectFormatters, arg0: float, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectFormatters", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getTimeFormat(self: _wulf.PyObjectFormatters, arg0: float, arg1: int) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectLayoutManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "createAbsoluteLayout", 
    "destroyLayout", 
    "pyClear"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### _wulf.PyObjectLayoutManager.createAbsoluteLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createAbsoluteLayout(self: _wulf.PyObjectLayoutManager) -> int


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectLayoutManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createAbsoluteLayout(self: _wulf.PyObjectLayoutManager) -> int\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectLayoutManager.destroyLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroyLayout(self: _wulf.PyObjectLayoutManager, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectLayoutManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroyLayout(self: _wulf.PyObjectLayoutManager, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectLayoutManager.pyClear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pyClear(self: _wulf.PyObjectLayoutManager) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectLayoutManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pyClear(self: _wulf.PyObjectLayoutManager) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "commit", 
    "create", 
    "getSize", 
    "hold", 
    "rollback", 
    "toString"
  ], 
  "bases": [
    "_wulf.PyObjectPresentation"
  ]
}

### _wulf.PyObjectMap.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap.commit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

commit(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "commit(self: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

create(arg0: BW::WULF::ValueType, arg1: BW::WULF::ValueType, arg2: BW::ScriptObject) -> _wulf.PyObjectMap


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "create(arg0: BW::WULF::ValueType, arg1: BW::WULF::ValueType, arg2: BW::ScriptObject) -> _wulf.PyObjectMap\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap.getSize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSize(self: _wulf.PyObjectMap) -> int


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSize(self: _wulf.PyObjectMap) -> int\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap.hold

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hold(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hold(self: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap.rollback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rollback(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rollback(self: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap.toString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

toString(self: _wulf.PyObjectMap) -> unicode


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "toString(self: _wulf.PyObjectMap) -> unicode\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_ARRAY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_NUMBER_ARRAY.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_ARRAY.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_ARRAY.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_ARRAY.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int, arg1: _wulf.PyObjectArray) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_NUMBER_ARRAY, arg0: int, arg1: _wulf.PyObjectArray) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_BOOL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_NUMBER_BOOL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_NUMBER_BOOL, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_NUMBER_BOOL, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_BOOL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_NUMBER_BOOL, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_NUMBER_BOOL, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_BOOL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_NUMBER_BOOL, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_NUMBER_BOOL, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_BOOL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_NUMBER_BOOL, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_NUMBER_BOOL, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_MAP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_NUMBER_MAP.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_MAP.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_MAP.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_MAP.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int, arg1: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_NUMBER_MAP, arg0: int, arg1: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_NUMBER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_NUMBER_NUMBER.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_NUMBER_NUMBER, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_NUMBER_NUMBER, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_NUMBER.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_NUMBER_NUMBER, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_NUMBER_NUMBER, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_NUMBER.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_NUMBER_NUMBER, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_NUMBER_NUMBER, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_NUMBER.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_NUMBER_NUMBER, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_NUMBER_NUMBER, arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_REAL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_NUMBER_REAL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_NUMBER_REAL, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_NUMBER_REAL, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_REAL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_NUMBER_REAL, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_NUMBER_REAL, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_REAL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_NUMBER_REAL, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_NUMBER_REAL, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_REAL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_NUMBER_REAL, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_NUMBER_REAL, arg0: int, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_RESOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_NUMBER_RESOURCE.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_NUMBER_RESOURCE, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_NUMBER_RESOURCE, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_RESOURCE.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_NUMBER_RESOURCE, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_NUMBER_RESOURCE, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_RESOURCE.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_NUMBER_RESOURCE, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_NUMBER_RESOURCE, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_RESOURCE.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_NUMBER_RESOURCE, arg0: int, arg1: BW::WULF::ResIndex) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_NUMBER_RESOURCE, arg0: int, arg1: BW::WULF::ResIndex) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_STRING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_NUMBER_STRING.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_NUMBER_STRING, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_NUMBER_STRING, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_STRING.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_NUMBER_STRING, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_NUMBER_STRING, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_STRING.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_NUMBER_STRING, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_NUMBER_STRING, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_STRING.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_NUMBER_STRING, arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_NUMBER_STRING, arg0: int, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_VIEW_MODEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_NUMBER_VIEW_MODEL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_VIEW_MODEL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_VIEW_MODEL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_NUMBER_VIEW_MODEL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int, arg1: BW::WULF::PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_NUMBER_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_NUMBER_VIEW_MODEL, arg0: int, arg1: BW::WULF::PyObjectViewModel) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_ARRAY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_RESOURCE_ARRAY.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_ARRAY.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_ARRAY.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_ARRAY.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex, arg1: _wulf.PyObjectArray) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_RESOURCE_ARRAY, arg0: BW::WULF::ResIndex, arg1: _wulf.PyObjectArray) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_BOOL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_RESOURCE_BOOL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_RESOURCE_BOOL, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_RESOURCE_BOOL, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_BOOL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_RESOURCE_BOOL, arg0: BW::WULF::ResIndex) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_RESOURCE_BOOL, arg0: BW::WULF::ResIndex) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_BOOL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_RESOURCE_BOOL, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_RESOURCE_BOOL, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_BOOL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_RESOURCE_BOOL, arg0: BW::WULF::ResIndex, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_RESOURCE_BOOL, arg0: BW::WULF::ResIndex, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_MAP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_RESOURCE_MAP.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_MAP.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_MAP.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_MAP.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex, arg1: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_RESOURCE_MAP, arg0: BW::WULF::ResIndex, arg1: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_NUMBER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_RESOURCE_NUMBER.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_RESOURCE_NUMBER, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_RESOURCE_NUMBER, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_NUMBER.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_RESOURCE_NUMBER, arg0: BW::WULF::ResIndex) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_RESOURCE_NUMBER, arg0: BW::WULF::ResIndex) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_NUMBER.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_RESOURCE_NUMBER, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_RESOURCE_NUMBER, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_NUMBER.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_RESOURCE_NUMBER, arg0: BW::WULF::ResIndex, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_RESOURCE_NUMBER, arg0: BW::WULF::ResIndex, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_REAL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_RESOURCE_REAL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_RESOURCE_REAL, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_RESOURCE_REAL, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_REAL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_RESOURCE_REAL, arg0: BW::WULF::ResIndex) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_RESOURCE_REAL, arg0: BW::WULF::ResIndex) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_REAL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_RESOURCE_REAL, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_RESOURCE_REAL, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_REAL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_RESOURCE_REAL, arg0: BW::WULF::ResIndex, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_RESOURCE_REAL, arg0: BW::WULF::ResIndex, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_RESOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_RESOURCE_RESOURCE.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_RESOURCE_RESOURCE, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_RESOURCE_RESOURCE, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_RESOURCE.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_RESOURCE_RESOURCE, arg0: BW::WULF::ResIndex) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_RESOURCE_RESOURCE, arg0: BW::WULF::ResIndex) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_RESOURCE.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_RESOURCE_RESOURCE, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_RESOURCE_RESOURCE, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_RESOURCE.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_RESOURCE_RESOURCE, arg0: BW::WULF::ResIndex, arg1: BW::WULF::ResIndex) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_RESOURCE_RESOURCE, arg0: BW::WULF::ResIndex, arg1: BW::WULF::ResIndex) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_STRING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_RESOURCE_STRING.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_RESOURCE_STRING, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_RESOURCE_STRING, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_STRING.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_RESOURCE_STRING, arg0: BW::WULF::ResIndex) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_RESOURCE_STRING, arg0: BW::WULF::ResIndex) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_STRING.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_RESOURCE_STRING, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_RESOURCE_STRING, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_STRING.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_RESOURCE_STRING, arg0: BW::WULF::ResIndex, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_RESOURCE_STRING, arg0: BW::WULF::ResIndex, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_VIEW_MODEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_RESOURCE_VIEW_MODEL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_VIEW_MODEL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_VIEW_MODEL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_RESOURCE_VIEW_MODEL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex, arg1: BW::WULF::PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_RESOURCE_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_RESOURCE_VIEW_MODEL, arg0: BW::WULF::ResIndex, arg1: BW::WULF::PyObjectViewModel) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_ARRAY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_STRING_ARRAY.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_ARRAY.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_ARRAY.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_ARRAY.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode, arg1: _wulf.PyObjectArray) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_ARRAY", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_STRING_ARRAY, arg0: unicode, arg1: _wulf.PyObjectArray) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_BOOL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_STRING_BOOL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_STRING_BOOL, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_STRING_BOOL, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_BOOL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_STRING_BOOL, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_STRING_BOOL, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_BOOL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_STRING_BOOL, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_STRING_BOOL, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_BOOL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_STRING_BOOL, arg0: unicode, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_BOOL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_STRING_BOOL, arg0: unicode, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_MAP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_STRING_MAP.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_MAP.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_MAP.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_MAP.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode, arg1: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_MAP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_STRING_MAP, arg0: unicode, arg1: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_NUMBER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_STRING_NUMBER.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_STRING_NUMBER, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_STRING_NUMBER, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_NUMBER.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_STRING_NUMBER, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_STRING_NUMBER, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_NUMBER.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_STRING_NUMBER, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_STRING_NUMBER, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_NUMBER.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_STRING_NUMBER, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_NUMBER", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_STRING_NUMBER, arg0: unicode, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_REAL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_STRING_REAL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_STRING_REAL, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_STRING_REAL, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_REAL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_STRING_REAL, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_STRING_REAL, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_REAL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_STRING_REAL, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_STRING_REAL, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_REAL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_STRING_REAL, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_REAL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_STRING_REAL, arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_RESOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_STRING_RESOURCE.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_STRING_RESOURCE, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_STRING_RESOURCE, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_RESOURCE.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_STRING_RESOURCE, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_STRING_RESOURCE, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_RESOURCE.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_STRING_RESOURCE, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_STRING_RESOURCE, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_RESOURCE.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_STRING_RESOURCE, arg0: unicode, arg1: BW::WULF::ResIndex) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_RESOURCE", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_STRING_RESOURCE, arg0: unicode, arg1: BW::WULF::ResIndex) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_STRING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_STRING_STRING.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_STRING_STRING, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_STRING_STRING, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_STRING.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_STRING_STRING, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_STRING_STRING, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_STRING.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_STRING_STRING, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_STRING_STRING, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_STRING.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectMap_STRING_STRING, arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_STRING", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectMap_STRING_STRING, arg0: unicode, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_VIEW_MODEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "contains", 
    "getValue", 
    "removeItem", 
    "setValue"
  ], 
  "bases": [
    "_wulf.PyObjectMap"
  ]
}

### _wulf.PyObjectMap_STRING_VIEW_MODEL.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "contains(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_VIEW_MODEL.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_VIEW_MODEL.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeItem(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeItem(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectMap_STRING_VIEW_MODEL.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(*args, **kwargs)
Overloaded function.

1. setValue(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode, arg1: None) -> None

2. setValue(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode, arg1: BW::WULF::PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectMap_STRING_VIEW_MODEL", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(*args, **kwargs)\nOverloaded function.\n\n1. setValue(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode, arg1: None) -> None\n\n2. setValue(self: _wulf.PyObjectMap_STRING_VIEW_MODEL, arg0: unicode, arg1: BW::WULF::PyObjectViewModel) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectPresentation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bindPyObject", 
    "object", 
    "unbindPyObject"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _wulf.PyObjectPresentation.bindPyObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bindPyObject(self: _wulf.PyObjectPresentation, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectPresentation", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bindPyObject(self: _wulf.PyObjectPresentation, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectPresentation.object

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectPresentation"
}

### _wulf.PyObjectPresentation.unbindPyObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unbindPyObject(self: _wulf.PyObjectPresentation) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectPresentation", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unbindPyObject(self: _wulf.PyObjectPresentation) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectResourceManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getImagePath", 
    "getRootNode", 
    "getSoundEffectId", 
    "getTranslatedPluralText", 
    "getTranslatedText"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### _wulf.PyObjectResourceManager.getImagePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getImagePath(self: _wulf.PyObjectResourceManager, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectResourceManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getImagePath(self: _wulf.PyObjectResourceManager, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectResourceManager.getRootNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRootNode(self: _wulf.PyObjectResourceManager) -> _wulf.ResAccessor


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectResourceManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getRootNode(self: _wulf.PyObjectResourceManager) -> _wulf.ResAccessor\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectResourceManager.getSoundEffectId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSoundEffectId(self: _wulf.PyObjectResourceManager, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectResourceManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSoundEffectId(self: _wulf.PyObjectResourceManager, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectResourceManager.getTranslatedPluralText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getTranslatedPluralText(self: _wulf.PyObjectResourceManager, value: int, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectResourceManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getTranslatedPluralText(self: _wulf.PyObjectResourceManager, value: int, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectResourceManager.getTranslatedText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getTranslatedText(self: _wulf.PyObjectResourceManager, value: int, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectResourceManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getTranslatedText(self: _wulf.PyObjectResourceManager, value: int, args: BW::ScriptObject = None) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectTutorial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "getModel", 
    "setModel"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### _wulf.PyObjectTutorial.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: _wulf.PyObjectTutorial) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectTutorial", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: _wulf.PyObjectTutorial) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectTutorial.getModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getModel(self: _wulf.PyObjectTutorial) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectTutorial", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getModel(self: _wulf.PyObjectTutorial) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectTutorial.setModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setModel(self: _wulf.PyObjectTutorial, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectTutorial", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setModel(self: _wulf.PyObjectTutorial, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectUILogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "getModel", 
    "setModel"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### _wulf.PyObjectUILogger.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: _wulf.PyObjectUILogger) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectUILogger", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: _wulf.PyObjectUILogger) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectUILogger.getModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getModel(self: _wulf.PyObjectUILogger) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectUILogger", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getModel(self: _wulf.PyObjectUILogger) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectUILogger.setModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setModel(self: _wulf.PyObjectUILogger, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectUILogger", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setModel(self: _wulf.PyObjectUILogger, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView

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

### _wulf.PyObjectView.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addChild(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addChild(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.checkViewFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

checkViewFlags(self: _wulf.PyObjectView, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "checkViewFlags(self: _wulf.PyObjectView, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: _wulf.PyObjectView) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.getChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getChild(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getChild(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.getParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getParent(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getParent(self: _wulf.PyObjectView) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.getParentWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getParentWindow(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getParentWindow(self: _wulf.PyObjectView) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.getSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSubView(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSubView(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.getWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWindow(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getWindow(self: _wulf.PyObjectView) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectView"
}

### _wulf.PyObjectView.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load(self: _wulf.PyObjectView) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeChild(self: _wulf.PyObjectView, arg0: int, arg1: bool) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeChild(self: _wulf.PyObjectView, arg0: int, arg1: bool) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.setSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSubView(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectView", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSubView(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectView.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectView"
}

### _wulf.PyObjectView.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectView"
}

### _wulf.PyObjectView.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectView"
}

### _wulf.PyObjectView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectView"
}

### _wulf.PyObjectView.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectView"
}

### _wulf.PyObjectViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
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
    "pybind11_builtins.pybind11_object"
  ]
}

### _wulf.PyObjectViewEvent.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectViewEvent"
}

### _wulf.PyObjectViewEvent.contentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectViewEvent"
}

### _wulf.PyObjectViewEvent.decoratorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectViewEvent"
}

### _wulf.PyObjectViewEvent.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectViewEvent"
}

### _wulf.PyObjectViewEvent.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectViewEvent"
}

### _wulf.PyObjectViewEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getArgument(self: _wulf.PyObjectViewEvent, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewEvent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getArgument(self: _wulf.PyObjectViewEvent, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewEvent.hasArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasArgument(self: _wulf.PyObjectViewEvent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewEvent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hasArgument(self: _wulf.PyObjectViewEvent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewEvent.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectViewEvent"
}

### _wulf.PyObjectViewEvent.mouse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectViewEvent"
}

### _wulf.PyObjectViewEvent.targetViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectViewEvent"
}

### _wulf.PyObjectViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "addArrayField", 
    "addBoolField", 
    "addCommand", 
    "addField", 
    "addMapField", 
    "addNumberField", 
    "addRealField", 
    "addResourceField", 
    "addStringField", 
    "addViewModelField", 
    "commit", 
    "getArray", 
    "getBool", 
    "getMap", 
    "getNumber", 
    "getReal", 
    "getResource", 
    "getString", 
    "getValue", 
    "getViewModel", 
    "hold", 
    "rollback", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setValue", 
    "setViewModel", 
    "toString"
  ], 
  "bases": [
    "_wulf.PyObjectPresentation"
  ]
}

### _wulf.PyObjectViewModel.addArrayField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addArrayField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addArrayField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addBoolField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addBoolField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addBoolField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addCommand(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: _wulf.PyObjectCommand) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addCommand(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: _wulf.PyObjectCommand) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int, arg2: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addMapField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addMapField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addMapField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addNumberField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addNumberField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addNumberField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addRealField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addRealField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addRealField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addResourceField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addResourceField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addResourceField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addStringField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStringField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStringField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.addViewModelField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addViewModelField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addViewModelField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.commit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

commit(self: _wulf.PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "commit(self: _wulf.PyObjectViewModel) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getArray(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getArray(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getBool(self: _wulf.PyObjectViewModel, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getBool(self: _wulf.PyObjectViewModel, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getMap(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getMap(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNumber(self: _wulf.PyObjectViewModel, arg0: int) -> int


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getNumber(self: _wulf.PyObjectViewModel, arg0: int) -> int\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getReal(self: _wulf.PyObjectViewModel, arg0: int) -> float


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getReal(self: _wulf.PyObjectViewModel, arg0: int) -> float\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getResource(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getResource(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getString(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getString(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getValue(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.getViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getViewModel(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getViewModel(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.hold

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hold(self: _wulf.PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hold(self: _wulf.PyObjectViewModel) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.rollback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rollback(self: _wulf.PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rollback(self: _wulf.PyObjectViewModel) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setArray(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setArray(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBool(self: _wulf.PyObjectViewModel, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBool(self: _wulf.PyObjectViewModel, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMap(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMap(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setNumber(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setNumber(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setReal(self: _wulf.PyObjectViewModel, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setReal(self: _wulf.PyObjectViewModel, arg0: int, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setResource(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setResource(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setString(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setString(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectViewModel, arg0: int, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setValue(self: _wulf.PyObjectViewModel, arg0: int, arg1: int, arg2: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.setViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setViewModel(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setViewModel(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewModel.toString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

toString(self: _wulf.PyObjectViewModel) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectViewModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "toString(self: _wulf.PyObjectViewModel) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectViewSettings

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

### _wulf.PyObjectViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectViewSettings"
}

### _wulf.PyObjectViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectViewSettings"
}

### _wulf.PyObjectViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectViewSettings"
}

### _wulf.PyObjectViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectViewSettings"
}

### _wulf.PyObjectWindow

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

### _wulf.PyObjectWindow.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.calculateGlobalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.checkWindowFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

checkWindowFlags(self: _wulf.PyObjectWindow, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "checkWindowFlags(self: _wulf.PyObjectWindow, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hide(self: _wulf.PyObjectWindow, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hide(self: _wulf.PyObjectWindow, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isHidden(self: _wulf.PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isHidden(self: _wulf.PyObjectWindow) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.isModal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isModal(self: _wulf.PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isModal(self: _wulf.PyObjectWindow) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.reload

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reload(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reload(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.resetLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetLayer(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetLayer(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.setContent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setContent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setContent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.setDecorator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDecorator(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDecorator(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.setLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLayer(self: _wulf.PyObjectWindow, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLayer(self: _wulf.PyObjectWindow, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.setParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setParent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

show(self: _wulf.PyObjectWindow, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "show(self: _wulf.PyObjectWindow, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.tryFocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tryFocus(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindow", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tryFocus(self: _wulf.PyObjectWindow) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindow.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.windowPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.windowSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindow.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindow"
}

### _wulf.PyObjectWindowSettings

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

### _wulf.PyObjectWindowSettings.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectWindowSettings"
}

### _wulf.PyObjectWindowSettings.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectWindowSettings"
}

### _wulf.PyObjectWindowSettings.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectWindowSettings"
}

### _wulf.PyObjectWindowSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectWindowSettings"
}

### _wulf.PyObjectWindowSettings.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectWindowSettings"
}

### _wulf.PyObjectWindowSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectWindowSettings"
}

### _wulf.PyObjectWindowSettings.ownerViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectWindowSettings"
}

### _wulf.PyObjectWindowSettings.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "_wulf.PyObjectWindowSettings"
}

### _wulf.PyObjectWindowsArea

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

### _wulf.PyObjectWindowsArea.addPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsArea.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.PyObjectWindowsArea"
}

### _wulf.PyObjectWindowsArea.cascadePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cascadePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cascadePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsArea.centerPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

centerPyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "centerPyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsArea.getFirstPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsArea.getLastPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getLastPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getLastPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsArea.getNextPyNeighbor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNextPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getNextPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsArea.getPreviousPyNeighbor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPreviousPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPreviousPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsArea.movePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

movePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "movePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsArea.removePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsArea", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addPyWindowsArea", 
    "findPyViews", 
    "findPyWindows", 
    "getMainWindow", 
    "getPyView", 
    "getPyViewsByLayoutId", 
    "getPyWindow", 
    "getPyWindowsArea", 
    "pyClear", 
    "removePyWindowsArea"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### _wulf.PyObjectWindowsManager.addPyWindowsArea

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPyWindowsArea(self: _wulf.PyObjectWindowsManager, arg0: int, arg1: _wulf.PyObjectWindowsArea) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPyWindowsArea(self: _wulf.PyObjectWindowsManager, arg0: int, arg1: _wulf.PyObjectWindowsArea) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.findPyViews

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findPyViews(self: _wulf.PyObjectWindowsManager, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "findPyViews(self: _wulf.PyObjectWindowsManager, arg0: BW::ScriptObject) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.findPyWindows

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findPyWindows(self: _wulf.PyObjectWindowsManager, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "findPyWindows(self: _wulf.PyObjectWindowsManager, arg0: BW::ScriptObject) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.getMainWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getMainWindow(self: _wulf.PyObjectWindowsManager) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getMainWindow(self: _wulf.PyObjectWindowsManager) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.getPyView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPyView(self: _wulf.PyObjectWindowsManager, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPyView(self: _wulf.PyObjectWindowsManager, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.getPyViewsByLayoutId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPyViewsByLayoutId(self: _wulf.PyObjectWindowsManager, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPyViewsByLayoutId(self: _wulf.PyObjectWindowsManager, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.getPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPyWindow(self: _wulf.PyObjectWindowsManager, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPyWindow(self: _wulf.PyObjectWindowsManager, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.getPyWindowsArea

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPyWindowsArea(self: _wulf.PyObjectWindowsManager, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPyWindowsArea(self: _wulf.PyObjectWindowsManager, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.pyClear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pyClear(self: _wulf.PyObjectWindowsManager) -> None


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pyClear(self: _wulf.PyObjectWindowsManager) -> None\n", 
    "kind": "native_callable"
  }
}

### _wulf.PyObjectWindowsManager.removePyWindowsArea

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePyWindowsArea(self: _wulf.PyObjectWindowsManager, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "_wulf.PyObjectWindowsManager", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePyWindowsArea(self: _wulf.PyObjectWindowsManager, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.ResAccessor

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

### _wulf.ResAccessor.dyn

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
  "owner_class": "_wulf.ResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dyn(*args, **kwargs)\nOverloaded function.\n\n1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nReturn the child node named `attr` (str) or indexed `attr` (int),\nwithout raising if it doesn't exist - check the result's validity\n(bool(node)) before using it.\n\n2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nReturn the child node named/indexed `attr`, or `default` (or the\n'invalid' node if `default` is None) when no such child exists.\n", 
    "kind": "native_callable"
  }
}

### _wulf.ResAccessor.exists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).


Attributes JSON:
{
  "owner_class": "_wulf.ResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "exists(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node has an actual resource attached (not just a folder).\n", 
    "kind": "native_callable"
  }
}

### _wulf.ResAccessor.isValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).


Attributes JSON:
{
  "owner_class": "_wulf.ResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isValid(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node is a valid, currently available resource (same as bool()).\n", 
    "kind": "native_callable"
  }
}

### _wulf.ResAccessor.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.


Attributes JSON:
{
  "owner_class": "_wulf.ResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: _wulf.ResAccessor) -> list\n\nReturn a list of (name, ResAccessor) tuples for every currently\navailable direct child.\n", 
    "kind": "native_callable"
  }
}

### _wulf.ResAccessor.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.


Attributes JSON:
{
  "owner_class": "_wulf.ResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: _wulf.ResAccessor) -> list\n\nReturn the list of this node's direct child names.\n", 
    "kind": "native_callable"
  }
}

### _wulf.ResAccessor.length

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).


Attributes JSON:
{
  "owner_class": "_wulf.ResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "length(self: _wulf.ResAccessor) -> int\n\nReturn the number of direct children of this node (same as len()).\n", 
    "kind": "native_callable"
  }
}

### _wulf.ResAccessor.num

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
  "owner_class": "_wulf.ResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "num(*args, **kwargs)\nOverloaded function.\n\n1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nAlias for dyn(attr) - access a child whose name is a digit-prefixed\n(e.g. numeric) key.\n\n2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nAlias for dyn(attr, default) - access a child whose name is a\ndigit-prefixed (e.g. numeric) key, with a fallback default.\n", 
    "kind": "native_callable"
  }
}

### _wulf.ResAccessor.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.


Attributes JSON:
{
  "owner_class": "_wulf.ResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: _wulf.ResAccessor) -> list\n\nReturn a list of ResAccessor for every currently available direct child.\n", 
    "kind": "native_callable"
  }
}

### _wulf.Resource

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

### _wulf.ValueType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  REAL

  MAP

  NONE

  RESOURCE

  STRING

  VIEW_MODEL

  BOOL

  ARRAY

  NUMBER

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARRAY", 
    "BOOL", 
    "MAP", 
    "NONE", 
    "NUMBER", 
    "REAL", 
    "RESOURCE", 
    "STRING", 
    "VIEW_MODEL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### _wulf.ValueType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "_wulf.ValueType"
}

### _wulf.caseMap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

caseMap(arg0: unicode, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "caseMap(arg0: unicode, arg1: int) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.getDateFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getDateFormat(arg0: float, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getDateFormat(arg0: float, arg1: int) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.getImagePath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getImagePath(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getImagePath(arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.getLayoutPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getLayoutPath(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getLayoutPath(arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.getNumberFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getNumberFormat(arg0: int, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getNumberFormat(arg0: int, arg1: int) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.getRealFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getRealFormat(value: float, type: int, fractionLen: int = 2) -> BW::ScriptString


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getRealFormat(value: float, type: int, fractionLen: int = 2) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.getSoundEffectId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getSoundEffectId(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getSoundEffectId(arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.getTimeFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTimeFormat(arg0: float, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getTimeFormat(arg0: float, arg1: int) -> BW::ScriptString\n", 
    "kind": "native_callable"
  }
}

### _wulf.getTranslatedKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedKey(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getTranslatedKey(arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.getTranslatedPluralText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedPluralText(key: unicode, pluralKey: unicode, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getTranslatedPluralText(key: unicode, pluralKey: unicode, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.getTranslatedPluralTextByResId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedPluralTextByResId(key: int, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getTranslatedPluralTextByResId(key: int, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.getTranslatedText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedText(key: unicode, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getTranslatedText(key: unicode, args: BW::ScriptObject = None) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.getTranslatedTextByResId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedTextByResId(value: int, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getTranslatedTextByResId(value: int, args: BW::ScriptObject = None) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _wulf.isTranslatedKeyValid

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isTranslatedKeyValid(arg0: unicode) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isTranslatedKeyValid(arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### _wulf.isTranslatedTextExisted

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isTranslatedTextExisted(arg0: unicode) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isTranslatedTextExisted(arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _wulf.PyGuiApplication — DECLARES_METHOD → _wulf.PyGuiApplication.destroy (Runtime class dictionary)
- _wulf.PyGuiApplication — DECLARES_METHOD → _wulf.PyGuiApplication.initialize (Runtime class dictionary)
- _wulf.PyGuiApplication — DECLARES_METHOD → _wulf.PyGuiApplication.isInitialized (Runtime class dictionary)
- _wulf.PyGuiApplication — DECLARES_METHOD → _wulf.PyGuiApplication.setServerTimeCallback (Runtime class dictionary)
- _wulf.PyGuiApplication — DECLARES_PROPERTY → _wulf.PyGuiApplication.formatters (Runtime property descriptor)
- _wulf.PyGuiApplication — DECLARES_PROPERTY → _wulf.PyGuiApplication.layoutManager (Runtime property descriptor)
- _wulf.PyGuiApplication — DECLARES_PROPERTY → _wulf.PyGuiApplication.resourceManager (Runtime property descriptor)
- _wulf.PyGuiApplication — DECLARES_PROPERTY → _wulf.PyGuiApplication.scale (Runtime property descriptor)
- _wulf.PyGuiApplication — DECLARES_PROPERTY → _wulf.PyGuiApplication.tutorial (Runtime property descriptor)
- _wulf.PyGuiApplication — DECLARES_PROPERTY → _wulf.PyGuiApplication.uiLogger (Runtime property descriptor)
- _wulf.PyGuiApplication — DECLARES_PROPERTY → _wulf.PyGuiApplication.windowsManager (Runtime property descriptor)
- _wulf.PyGuiApplication — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.addArray (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.addBool (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.addMap (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.addNumber (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.addReal (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.addResource (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.addString (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.addViewModel (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.clear (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.getSize (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.getValue (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.invalidate (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.removeValue (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.removeValues (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.reserve (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.setArray (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.setBool (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.setMap (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.setNumber (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.setReal (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.setResource (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.setString (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.setViewModel (Runtime class dictionary)
- _wulf.PyObjectArray — DECLARES_METHOD → _wulf.PyObjectArray.toString (Runtime class dictionary)
- _wulf.PyObjectArray — INHERITS → _wulf.PyObjectPresentation (Runtime class __bases__)
- _wulf.PyObjectCommand — DECLARES_METHOD → _wulf.PyObjectCommand.execute (Runtime class dictionary)
- _wulf.PyObjectCommand — DECLARES_PROPERTY → _wulf.PyObjectCommand.name (Runtime property descriptor)
- _wulf.PyObjectCommand — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectEntity — DECLARES_METHOD → _wulf.PyObjectEntity.bindPyObject (Runtime class dictionary)
- _wulf.PyObjectEntity — DECLARES_METHOD → _wulf.PyObjectEntity.unbindPyObject (Runtime class dictionary)
- _wulf.PyObjectEntity — DECLARES_PROPERTY → _wulf.PyObjectEntity.object (Runtime property descriptor)
- _wulf.PyObjectEntity — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _wulf.PyObjectFormatters — DECLARES_METHOD → _wulf.PyObjectFormatters.caseMap (Runtime class dictionary)
- _wulf.PyObjectFormatters — DECLARES_METHOD → _wulf.PyObjectFormatters.getDateFormat (Runtime class dictionary)
- _wulf.PyObjectFormatters — DECLARES_METHOD → _wulf.PyObjectFormatters.getNumberFormat (Runtime class dictionary)
- _wulf.PyObjectFormatters — DECLARES_METHOD → _wulf.PyObjectFormatters.getRealFormat (Runtime class dictionary)
- _wulf.PyObjectFormatters — DECLARES_METHOD → _wulf.PyObjectFormatters.getTimeFormat (Runtime class dictionary)
- _wulf.PyObjectFormatters — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectLayoutManager — DECLARES_METHOD → _wulf.PyObjectLayoutManager.createAbsoluteLayout (Runtime class dictionary)
- _wulf.PyObjectLayoutManager — DECLARES_METHOD → _wulf.PyObjectLayoutManager.destroyLayout (Runtime class dictionary)
- _wulf.PyObjectLayoutManager — DECLARES_METHOD → _wulf.PyObjectLayoutManager.pyClear (Runtime class dictionary)
- _wulf.PyObjectLayoutManager — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectMap_NUMBER_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_ARRAY.contains (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_ARRAY.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_ARRAY.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_ARRAY.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_ARRAY — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_NUMBER_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_BOOL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_BOOL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_BOOL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_BOOL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_BOOL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_NUMBER_MAP — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_MAP.contains (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_MAP — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_MAP.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_MAP — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_MAP.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_MAP — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_MAP.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_MAP — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_NUMBER_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_NUMBER.contains (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_NUMBER.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_NUMBER.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_NUMBER.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_NUMBER — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_NUMBER_REAL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_REAL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_REAL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_REAL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_REAL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_REAL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_REAL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_REAL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_REAL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_NUMBER_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_RESOURCE.contains (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_RESOURCE.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_RESOURCE.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_RESOURCE.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_RESOURCE — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_NUMBER_STRING — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_STRING.contains (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_STRING — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_STRING.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_STRING — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_STRING.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_STRING — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_STRING.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_STRING — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_NUMBER_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_VIEW_MODEL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_VIEW_MODEL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_VIEW_MODEL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_NUMBER_VIEW_MODEL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_NUMBER_VIEW_MODEL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_RESOURCE_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_ARRAY.contains (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_ARRAY.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_ARRAY.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_ARRAY.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_ARRAY — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_RESOURCE_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_BOOL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_BOOL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_BOOL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_BOOL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_BOOL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_RESOURCE_MAP — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_MAP.contains (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_MAP — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_MAP.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_MAP — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_MAP.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_MAP — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_MAP.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_MAP — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_RESOURCE_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_NUMBER.contains (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_NUMBER.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_NUMBER.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_NUMBER.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_NUMBER — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_RESOURCE_REAL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_REAL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_REAL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_REAL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_REAL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_REAL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_REAL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_REAL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_REAL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_RESOURCE_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_RESOURCE.contains (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_RESOURCE.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_RESOURCE.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_RESOURCE.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_RESOURCE — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_RESOURCE_STRING — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_STRING.contains (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_STRING — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_STRING.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_STRING — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_STRING.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_STRING — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_STRING.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_STRING — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_RESOURCE_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_VIEW_MODEL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_VIEW_MODEL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_VIEW_MODEL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_RESOURCE_VIEW_MODEL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_RESOURCE_VIEW_MODEL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_STRING_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_STRING_ARRAY.contains (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_STRING_ARRAY.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_STRING_ARRAY.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_ARRAY — DECLARES_METHOD → _wulf.PyObjectMap_STRING_ARRAY.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_ARRAY — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_STRING_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_BOOL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_BOOL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_BOOL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_BOOL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_BOOL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_BOOL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_STRING_MAP — DECLARES_METHOD → _wulf.PyObjectMap_STRING_MAP.contains (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_MAP — DECLARES_METHOD → _wulf.PyObjectMap_STRING_MAP.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_MAP — DECLARES_METHOD → _wulf.PyObjectMap_STRING_MAP.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_MAP — DECLARES_METHOD → _wulf.PyObjectMap_STRING_MAP.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_MAP — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_STRING_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_STRING_NUMBER.contains (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_STRING_NUMBER.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_STRING_NUMBER.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_NUMBER — DECLARES_METHOD → _wulf.PyObjectMap_STRING_NUMBER.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_NUMBER — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_STRING_REAL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_REAL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_REAL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_REAL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_REAL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_REAL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_REAL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_REAL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_REAL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_STRING_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_STRING_RESOURCE.contains (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_STRING_RESOURCE.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_STRING_RESOURCE.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_RESOURCE — DECLARES_METHOD → _wulf.PyObjectMap_STRING_RESOURCE.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_RESOURCE — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_STRING_STRING — DECLARES_METHOD → _wulf.PyObjectMap_STRING_STRING.contains (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_STRING — DECLARES_METHOD → _wulf.PyObjectMap_STRING_STRING.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_STRING — DECLARES_METHOD → _wulf.PyObjectMap_STRING_STRING.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_STRING — DECLARES_METHOD → _wulf.PyObjectMap_STRING_STRING.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_STRING — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap_STRING_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_VIEW_MODEL.contains (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_VIEW_MODEL.getValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_VIEW_MODEL.removeItem (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_VIEW_MODEL — DECLARES_METHOD → _wulf.PyObjectMap_STRING_VIEW_MODEL.setValue (Runtime class dictionary)
- _wulf.PyObjectMap_STRING_VIEW_MODEL — INHERITS → _wulf.PyObjectMap (Runtime class __bases__)
- _wulf.PyObjectMap — DECLARES_METHOD → _wulf.PyObjectMap.clear (Runtime class dictionary)
- _wulf.PyObjectMap — DECLARES_METHOD → _wulf.PyObjectMap.commit (Runtime class dictionary)
- _wulf.PyObjectMap — DECLARES_METHOD → _wulf.PyObjectMap.create (Runtime class dictionary)
- _wulf.PyObjectMap — DECLARES_METHOD → _wulf.PyObjectMap.getSize (Runtime class dictionary)
- _wulf.PyObjectMap — DECLARES_METHOD → _wulf.PyObjectMap.hold (Runtime class dictionary)
- _wulf.PyObjectMap — DECLARES_METHOD → _wulf.PyObjectMap.rollback (Runtime class dictionary)
- _wulf.PyObjectMap — DECLARES_METHOD → _wulf.PyObjectMap.toString (Runtime class dictionary)
- _wulf.PyObjectMap — INHERITS → _wulf.PyObjectPresentation (Runtime class __bases__)
- _wulf.PyObjectPresentation — DECLARES_METHOD → _wulf.PyObjectPresentation.bindPyObject (Runtime class dictionary)
- _wulf.PyObjectPresentation — DECLARES_METHOD → _wulf.PyObjectPresentation.unbindPyObject (Runtime class dictionary)
- _wulf.PyObjectPresentation — DECLARES_PROPERTY → _wulf.PyObjectPresentation.object (Runtime property descriptor)
- _wulf.PyObjectPresentation — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _wulf.PyObjectResourceManager — DECLARES_METHOD → _wulf.PyObjectResourceManager.getImagePath (Runtime class dictionary)
- _wulf.PyObjectResourceManager — DECLARES_METHOD → _wulf.PyObjectResourceManager.getRootNode (Runtime class dictionary)
- _wulf.PyObjectResourceManager — DECLARES_METHOD → _wulf.PyObjectResourceManager.getSoundEffectId (Runtime class dictionary)
- _wulf.PyObjectResourceManager — DECLARES_METHOD → _wulf.PyObjectResourceManager.getTranslatedPluralText (Runtime class dictionary)
- _wulf.PyObjectResourceManager — DECLARES_METHOD → _wulf.PyObjectResourceManager.getTranslatedText (Runtime class dictionary)
- _wulf.PyObjectResourceManager — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectTutorial — DECLARES_METHOD → _wulf.PyObjectTutorial.clear (Runtime class dictionary)
- _wulf.PyObjectTutorial — DECLARES_METHOD → _wulf.PyObjectTutorial.getModel (Runtime class dictionary)
- _wulf.PyObjectTutorial — DECLARES_METHOD → _wulf.PyObjectTutorial.setModel (Runtime class dictionary)
- _wulf.PyObjectTutorial — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectUILogger — DECLARES_METHOD → _wulf.PyObjectUILogger.clear (Runtime class dictionary)
- _wulf.PyObjectUILogger — DECLARES_METHOD → _wulf.PyObjectUILogger.getModel (Runtime class dictionary)
- _wulf.PyObjectUILogger — DECLARES_METHOD → _wulf.PyObjectUILogger.setModel (Runtime class dictionary)
- _wulf.PyObjectUILogger — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectViewEvent — DECLARES_METHOD → _wulf.PyObjectViewEvent.getArgument (Runtime class dictionary)
- _wulf.PyObjectViewEvent — DECLARES_METHOD → _wulf.PyObjectViewEvent.hasArgument (Runtime class dictionary)
- _wulf.PyObjectViewEvent — DECLARES_PROPERTY → _wulf.PyObjectViewEvent.bbox (Runtime property descriptor)
- _wulf.PyObjectViewEvent — DECLARES_PROPERTY → _wulf.PyObjectViewEvent.contentID (Runtime property descriptor)
- _wulf.PyObjectViewEvent — DECLARES_PROPERTY → _wulf.PyObjectViewEvent.decoratorID (Runtime property descriptor)
- _wulf.PyObjectViewEvent — DECLARES_PROPERTY → _wulf.PyObjectViewEvent.direction (Runtime property descriptor)
- _wulf.PyObjectViewEvent — DECLARES_PROPERTY → _wulf.PyObjectViewEvent.eventType (Runtime property descriptor)
- _wulf.PyObjectViewEvent — DECLARES_PROPERTY → _wulf.PyObjectViewEvent.isOn (Runtime property descriptor)
- _wulf.PyObjectViewEvent — DECLARES_PROPERTY → _wulf.PyObjectViewEvent.mouse (Runtime property descriptor)
- _wulf.PyObjectViewEvent — DECLARES_PROPERTY → _wulf.PyObjectViewEvent.targetViewID (Runtime property descriptor)
- _wulf.PyObjectViewEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addArrayField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addBoolField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addCommand (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addMapField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addNumberField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addRealField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addResourceField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addStringField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.addViewModelField (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.commit (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getArray (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getBool (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getMap (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getNumber (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getReal (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getResource (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getString (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getValue (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.getViewModel (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.hold (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.rollback (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setArray (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setBool (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setMap (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setNumber (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setReal (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setResource (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setString (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setValue (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.setViewModel (Runtime class dictionary)
- _wulf.PyObjectViewModel — DECLARES_METHOD → _wulf.PyObjectViewModel.toString (Runtime class dictionary)
- _wulf.PyObjectViewModel — INHERITS → _wulf.PyObjectPresentation (Runtime class __bases__)
- _wulf.PyObjectViewSettings — DECLARES_PROPERTY → _wulf.PyObjectViewSettings.flags (Runtime property descriptor)
- _wulf.PyObjectViewSettings — DECLARES_PROPERTY → _wulf.PyObjectViewSettings.layoutID (Runtime property descriptor)
- _wulf.PyObjectViewSettings — DECLARES_PROPERTY → _wulf.PyObjectViewSettings.model (Runtime property descriptor)
- _wulf.PyObjectViewSettings — DECLARES_PROPERTY → _wulf.PyObjectViewSettings.sharedLayoutID (Runtime property descriptor)
- _wulf.PyObjectViewSettings — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.addChild (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.checkViewFlags (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.destroy (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.getChild (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.getParent (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.getParentWindow (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.getSubView (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.getWindow (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.load (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.removeChild (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_METHOD → _wulf.PyObjectView.setSubView (Runtime class dictionary)
- _wulf.PyObjectView — DECLARES_PROPERTY → _wulf.PyObjectView.layoutID (Runtime property descriptor)
- _wulf.PyObjectView — DECLARES_PROPERTY → _wulf.PyObjectView.sharedLayoutID (Runtime property descriptor)
- _wulf.PyObjectView — DECLARES_PROPERTY → _wulf.PyObjectView.uniqueID (Runtime property descriptor)
- _wulf.PyObjectView — DECLARES_PROPERTY → _wulf.PyObjectView.viewFlags (Runtime property descriptor)
- _wulf.PyObjectView — DECLARES_PROPERTY → _wulf.PyObjectView.viewModel (Runtime property descriptor)
- _wulf.PyObjectView — DECLARES_PROPERTY → _wulf.PyObjectView.viewStatus (Runtime property descriptor)
- _wulf.PyObjectView — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectWindowSettings — DECLARES_PROPERTY → _wulf.PyObjectWindowSettings.areaID (Runtime property descriptor)
- _wulf.PyObjectWindowSettings — DECLARES_PROPERTY → _wulf.PyObjectWindowSettings.content (Runtime property descriptor)
- _wulf.PyObjectWindowSettings — DECLARES_PROPERTY → _wulf.PyObjectWindowSettings.decorator (Runtime property descriptor)
- _wulf.PyObjectWindowSettings — DECLARES_PROPERTY → _wulf.PyObjectWindowSettings.flags (Runtime property descriptor)
- _wulf.PyObjectWindowSettings — DECLARES_PROPERTY → _wulf.PyObjectWindowSettings.layer (Runtime property descriptor)
- _wulf.PyObjectWindowSettings — DECLARES_PROPERTY → _wulf.PyObjectWindowSettings.name (Runtime property descriptor)
- _wulf.PyObjectWindowSettings — DECLARES_PROPERTY → _wulf.PyObjectWindowSettings.ownerViewID (Runtime property descriptor)
- _wulf.PyObjectWindowSettings — DECLARES_PROPERTY → _wulf.PyObjectWindowSettings.parent (Runtime property descriptor)
- _wulf.PyObjectWindowSettings — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.addPyWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.cascadePyWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.centerPyWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.getFirstPyWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.getLastPyWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.getNextPyNeighbor (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.getPreviousPyNeighbor (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.movePyWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_METHOD → _wulf.PyObjectWindowsArea.removePyWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsArea — DECLARES_PROPERTY → _wulf.PyObjectWindowsArea.areaID (Runtime property descriptor)
- _wulf.PyObjectWindowsArea — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.addPyWindowsArea (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.findPyViews (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.findPyWindows (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.getMainWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.getPyView (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.getPyViewsByLayoutId (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.getPyWindow (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.getPyWindowsArea (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.pyClear (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — DECLARES_METHOD → _wulf.PyObjectWindowsManager.removePyWindowsArea (Runtime class dictionary)
- _wulf.PyObjectWindowsManager — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.checkWindowFlags (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.destroy (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.hide (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.isHidden (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.isModal (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.load (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.reload (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.resetLayer (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.setContent (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.setDecorator (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.setLayer (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.setParent (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.show (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_METHOD → _wulf.PyObjectWindow.tryFocus (Runtime class dictionary)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.areaID (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.calculateGlobalPosition (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.content (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.decorator (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.layer (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.parent (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.uniqueID (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.windowFlags (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.windowPosition (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.windowSize (Runtime property descriptor)
- _wulf.PyObjectWindow — DECLARES_PROPERTY → _wulf.PyObjectWindow.windowStatus (Runtime property descriptor)
- _wulf.PyObjectWindow — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- _wulf.ResAccessor — DECLARES_METHOD → _wulf.ResAccessor.dyn (Runtime class dictionary)
- _wulf.ResAccessor — DECLARES_METHOD → _wulf.ResAccessor.exists (Runtime class dictionary)
- _wulf.ResAccessor — DECLARES_METHOD → _wulf.ResAccessor.isValid (Runtime class dictionary)
- _wulf.ResAccessor — DECLARES_METHOD → _wulf.ResAccessor.items (Runtime class dictionary)
- _wulf.ResAccessor — DECLARES_METHOD → _wulf.ResAccessor.keys (Runtime class dictionary)
- _wulf.ResAccessor — DECLARES_METHOD → _wulf.ResAccessor.length (Runtime class dictionary)
- _wulf.ResAccessor — DECLARES_METHOD → _wulf.ResAccessor.num (Runtime class dictionary)
- _wulf.ResAccessor — DECLARES_METHOD → _wulf.ResAccessor.values (Runtime class dictionary)
- _wulf.ResAccessor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _wulf.Resource — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- _wulf.ValueType — DECLARES_PROPERTY → _wulf.ValueType.name (Runtime property descriptor)
- _wulf.ValueType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:57Z | runtime_introspection | Read-only REPL inventory: 352 symbols and 336 relationships.
