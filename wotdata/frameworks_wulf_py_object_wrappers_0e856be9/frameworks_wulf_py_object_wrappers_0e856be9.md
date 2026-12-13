# frameworks.wulf.py_object_wrappers runtime API

- Module: frameworks.wulf.py_object_wrappers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:18Z
- Symbols: 181
- Resources: 0

## Runtime symbols

### frameworks.wulf.py_object_wrappers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "IS_WEB", 
    "PyGuiApplication", 
    "PyObjectArray", 
    "PyObjectCommand", 
    "PyObjectMap", 
    "PyObjectView", 
    "PyObjectViewModel", 
    "PyObjectViewSettings", 
    "PyObjectWindow", 
    "PyObjectWindowSettings", 
    "PyObjectWindowsArea", 
    "PyResAccessor", 
    "Resource", 
    "ValueType", 
    "_py_objects", 
    "absolute_import", 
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

### frameworks.wulf.py_object_wrappers.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### frameworks.wulf.py_object_wrappers.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### frameworks.wulf.py_object_wrappers.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### frameworks.wulf.py_object_wrappers.PyGuiApplication.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyGuiApplication) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

initialize(self: _wulf.PyGuiApplication) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.isInitialized

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isInitialized(self: _wulf.PyGuiApplication) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.setServerTimeCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setServerTimeCallback(self: _wulf.PyGuiApplication, arg0: Callable[[], float]) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyGuiApplication.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyGuiApplication"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### frameworks.wulf.py_object_wrappers.PyObjectArray.addArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addArray(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addBool(self: _wulf.PyObjectArray, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addMap(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addNumber(self: _wulf.PyObjectArray, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addReal(self: _wulf.PyObjectArray, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addResource(self: _wulf.PyObjectArray, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addString(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.addViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addViewModel(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: _wulf.PyObjectArray) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.getSize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSize(self: _wulf.PyObjectArray) -> int


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectArray, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invalidate(self: _wulf.PyObjectArray) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.removeValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeValue(self: _wulf.PyObjectArray, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.removeValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeValues(self: _wulf.PyObjectArray, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.reserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reserve(self: _wulf.PyObjectArray, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setArray(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBool(self: _wulf.PyObjectArray, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMap(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setNumber(self: _wulf.PyObjectArray, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setReal(self: _wulf.PyObjectArray, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setResource(self: _wulf.PyObjectArray, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setString(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.setViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setViewModel(self: _wulf.PyObjectArray, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectArray.toString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

toString(self: _wulf.PyObjectArray) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectArray"
}

### frameworks.wulf.py_object_wrappers.PyObjectCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "execute", 
    "name"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### frameworks.wulf.py_object_wrappers.PyObjectCommand.execute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

execute(self: _wulf.PyObjectCommand, args: BW::ScriptDict = {}) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectCommand"
}

### frameworks.wulf.py_object_wrappers.PyObjectCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectCommand"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### frameworks.wulf.py_object_wrappers.PyObjectMap.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.commit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

commit(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

create(arg0: BW::WULF::ValueType, arg1: BW::WULF::ValueType, arg2: BW::ScriptObject) -> _wulf.PyObjectMap


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.getSize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSize(self: _wulf.PyObjectMap) -> int


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.hold

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hold(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.rollback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rollback(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectMap.toString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

toString(self: _wulf.PyObjectMap) -> unicode


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectMap"
}

### frameworks.wulf.py_object_wrappers.PyObjectView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### frameworks.wulf.py_object_wrappers.PyObjectView.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addChild(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.checkViewFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

checkViewFlags(self: _wulf.PyObjectView, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.getChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getChild(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.getParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getParent(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.getParentWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getParentWindow(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.getSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSubView(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.getWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWindow(self: _wulf.PyObjectView) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeChild(self: _wulf.PyObjectView, arg0: int, arg1: bool) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.setSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSubView(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectView.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectView"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addArrayField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addArrayField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addBoolField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addBoolField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addCommand(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: _wulf.PyObjectCommand) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addMapField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addMapField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addNumberField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addNumberField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addRealField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addRealField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addResourceField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addResourceField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addStringField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStringField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.addViewModelField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addViewModelField(self: _wulf.PyObjectViewModel, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.commit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

commit(self: _wulf.PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getArray(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getBool(self: _wulf.PyObjectViewModel, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getMap(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNumber(self: _wulf.PyObjectViewModel, arg0: int) -> int


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getReal(self: _wulf.PyObjectViewModel, arg0: int) -> float


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getResource(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getString(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getValue(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.getViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getViewModel(self: _wulf.PyObjectViewModel, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.hold

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hold(self: _wulf.PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.rollback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rollback(self: _wulf.PyObjectViewModel) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setArray(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBool(self: _wulf.PyObjectViewModel, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMap(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setNumber(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setReal(self: _wulf.PyObjectViewModel, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setResource(self: _wulf.PyObjectViewModel, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setString(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setValue(self: _wulf.PyObjectViewModel, arg0: int, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.setViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setViewModel(self: _wulf.PyObjectViewModel, arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewModel.toString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

toString(self: _wulf.PyObjectViewModel) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewModel"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectViewSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### frameworks.wulf.py_object_wrappers.PyObjectWindow.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.calculateGlobalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.checkWindowFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

checkWindowFlags(self: _wulf.PyObjectWindow, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hide(self: _wulf.PyObjectWindow, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isHidden(self: _wulf.PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.isModal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isModal(self: _wulf.PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.reload

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reload(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.resetLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetLayer(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.setContent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setContent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.setDecorator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDecorator(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.setLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLayer(self: _wulf.PyObjectWindow, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.setParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

show(self: _wulf.PyObjectWindow, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.tryFocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tryFocus(self: _wulf.PyObjectWindow) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.windowPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.windowSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindow.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindow"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.ownerViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowSettings"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.addPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.cascadePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cascadePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.centerPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

centerPyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getFirstPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getLastPyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getLastPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getNextPyNeighbor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNextPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getPreviousPyNeighbor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPreviousPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.movePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

movePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.removePyWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyObjectWindowsArea"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

Attributes JSON:
{
  "attribute_count": 21, 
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

### frameworks.wulf.py_object_wrappers.PyResAccessor.dyn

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
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor.exists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor.isValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor.length

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor.num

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
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.PyResAccessor.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.


Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_wrappers.PyResAccessor"
}

### frameworks.wulf.py_object_wrappers.Resource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frameworks.wulf.py_object_wrappers.ValueType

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
  "attribute_count": 24, 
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

### frameworks.wulf.py_object_wrappers.ValueType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_wrappers.ValueType"
}

### frameworks.wulf.py_object_wrappers.caseMap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

caseMap(arg0: unicode, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getDateFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getDateFormat(arg0: float, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getImagePath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getImagePath(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getLayoutPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getLayoutPath(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getNumberFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getNumberFormat(arg0: int, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getRealFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getRealFormat(value: float, type: int, fractionLen: int = 2) -> BW::ScriptString


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getSoundEffectId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getSoundEffectId(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getTimeFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTimeFormat(arg0: float, arg1: int) -> BW::ScriptString


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getTranslatedKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedKey(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getTranslatedPluralText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedPluralText(key: unicode, pluralKey: unicode, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getTranslatedPluralTextByResId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedPluralTextByResId(key: int, n: int, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getTranslatedText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedText(key: unicode, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.getTranslatedTextByResId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getTranslatedTextByResId(value: int, args: BW::ScriptObject = None) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.isTranslatedKeyValid

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isTranslatedKeyValid(arg0: unicode) -> bool


Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_wrappers.isTranslatedTextExisted

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isTranslatedTextExisted(arg0: unicode) -> bool


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyGuiApplication.destroy (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyGuiApplication.initialize (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyGuiApplication.isInitialized (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyGuiApplication.setServerTimeCallback (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyGuiApplication.formatters (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyGuiApplication.layoutManager (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyGuiApplication.resourceManager (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyGuiApplication.scale (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyGuiApplication.tutorial (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyGuiApplication.uiLogger (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyGuiApplication.windowsManager (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyGuiApplication — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.addArray (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.addBool (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.addMap (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.addNumber (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.addReal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.addResource (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.addString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.addViewModel (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.clear (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.getSize (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.getValue (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.invalidate (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.removeValue (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.removeValues (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.reserve (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.setArray (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.setBool (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.setMap (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.setNumber (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.setReal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.setResource (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.setString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.setViewModel (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectArray.toString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectArray — INHERITS → _wulf.PyObjectPresentation (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectCommand — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectCommand.execute (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectCommand — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectCommand.name (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectCommand — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectMap — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectMap.clear (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectMap.commit (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectMap.create (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectMap.getSize (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectMap.hold (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectMap.rollback (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectMap.toString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectMap — INHERITS → _wulf.PyObjectPresentation (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addArrayField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addBoolField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addCommand (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addMapField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addNumberField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addRealField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addResourceField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addStringField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.addViewModelField (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.commit (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getArray (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getBool (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getMap (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getNumber (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getReal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getResource (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getValue (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.getViewModel (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.hold (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.rollback (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setArray (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setBool (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setMap (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setNumber (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setReal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setResource (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setValue (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.setViewModel (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectViewModel.toString (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectViewModel — INHERITS → _wulf.PyObjectPresentation (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectViewSettings.flags (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectViewSettings.layoutID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectViewSettings.model (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectViewSettings.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectViewSettings — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.addChild (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.checkViewFlags (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.destroy (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.getChild (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.getParent (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.getParentWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.getSubView (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.getWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.load (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.removeChild (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectView.setSubView (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectView.layoutID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectView.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectView.uniqueID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectView.viewFlags (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectView.viewModel (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectView.viewStatus (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectView — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.areaID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.content (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.decorator (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.flags (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.layer (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.name (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.ownerViewID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowSettings.parent (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowSettings — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.addPyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.cascadePyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.centerPyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getFirstPyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getLastPyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getNextPyNeighbor (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.getPreviousPyNeighbor (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.movePyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.removePyWindow (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindowsArea.areaID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindowsArea — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.checkWindowFlags (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.destroy (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.hide (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.isHidden (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.isModal (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.load (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.reload (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.resetLayer (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.setContent (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.setDecorator (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.setLayer (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.setParent (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.show (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyObjectWindow.tryFocus (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.areaID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.calculateGlobalPosition (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.content (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.decorator (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.layer (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.parent (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.uniqueID (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.windowFlags (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.windowPosition (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.windowSize (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.PyObjectWindow.windowStatus (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.PyObjectWindow — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.PyResAccessor — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyResAccessor.dyn (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyResAccessor.exists (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyResAccessor.isValid (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyResAccessor.items (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyResAccessor.keys (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyResAccessor.length (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyResAccessor.num (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor — DECLARES_METHOD → frameworks.wulf.py_object_wrappers.PyResAccessor.values (Runtime class dictionary)
- frameworks.wulf.py_object_wrappers.PyResAccessor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.Resource — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers.ValueType — DECLARES_PROPERTY → frameworks.wulf.py_object_wrappers.ValueType.name (Runtime property descriptor)
- frameworks.wulf.py_object_wrappers.ValueType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.py_object_wrappers — IMPORTS → _wulf (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:31Z | runtime_introspection | Read-only REPL inventory: 181 symbols and 163 relationships.
