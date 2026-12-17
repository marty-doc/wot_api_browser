# gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView runtime API

- Module: gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:55Z
- Symbols: 143
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "Array", 
    "CancelButton", 
    "ConfirmButton", 
    "Currency", 
    "DeviceUpgradeDialogModel", 
    "DialogButtons", 
    "DialogTemplateView", 
    "GUI_ITEM_TYPE", 
    "IAppLoader", 
    "IItemsCache", 
    "ItemHighlightTypes", 
    "KpiItemModel", 
    "R", 
    "REQ_CRITERIA", 
    "STORE_CONSTANTS", 
    "UpgradableDeviceUpgradeConfirmView", 
    "_fillDeviceInfo", 
    "_getDowngradeInfo", 
    "_getUpgradeInfo", 
    "_logger", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "getKpiValueString", 
    "getSimpleTooltipFactory", 
    "initBalance", 
    "logging", 
    "showDeconstructionDeviceWindow"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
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
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array", 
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

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.CancelButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.ConfirmButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getBalance", 
    "getBalanceType", 
    "getCanGetMoreCurrency", 
    "getCurrencyValue", 
    "getCurrentModuleIdx", 
    "getDeviceImg", 
    "getDeviceName", 
    "getKpiItems", 
    "getKpiItemsType", 
    "getOverlayType", 
    "getPricesType", 
    "prices", 
    "setBalance", 
    "setCanGetMoreCurrency", 
    "setCurrencyValue", 
    "setCurrentModuleIdx", 
    "setDeviceImg", 
    "setDeviceName", 
    "setKpiItems", 
    "setOverlayType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getBalanceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getCanGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getCurrencyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getCurrentModuleIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getDeviceImg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getDeviceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getKpiItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getKpiItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getPricesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.prices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel"
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setBalance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setCanGetMoreCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setCurrencyValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setCurrentModuleIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setDeviceImg

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setDeviceName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setKpiItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/device_upgrade_dialog_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogButtons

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

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_DialogTemplateView__appLoader", 
    "_DialogTemplateView__buttonPresenters", 
    "_DialogTemplateView__focusingSystem", 
    "_DialogTemplateView__uniqueID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buttonClickHandler", 
    "_closeClickHandler", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "_subViews", 
    "addButton", 
    "clearDisplayFlags", 
    "createToolTipContent", 
    "dialogUniqueID", 
    "getButton", 
    "getSubView", 
    "removeBackgroundDimmer", 
    "setBackgroundDimmerAlpha", 
    "setBackgroundImagePath", 
    "setDisplayFlags", 
    "setFocusedIndex", 
    "setSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._buttonClickHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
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
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.addButton

- Kind: method
- Signature: (self, buttonPresenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonPresenter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.clearDisplayFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.dialogUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView"
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.getButton

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.getSubView

- Kind: method
- Signature: (self, placeHolderName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placeHolderName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.removeBackgroundDimmer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setBackgroundDimmerAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alpha"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setBackgroundImagePath

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setDisplayFlags

- Kind: method
- Signature: (self, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setFocusedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setSubView

- Kind: method
- Signature: (self, placeHolderName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "placeHolderName", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView"
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache"
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache"
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache"
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.ItemHighlightTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/item_highlight_types.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getValue", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/main_content/kpi_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/main_content/kpi_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/main_content/kpi_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/main_content/kpi_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/main_content/kpi_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.STORE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_UpgradableDeviceUpgradeConfirmView__appLoader", 
    "_UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency", 
    "_UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade", 
    "_UpgradableDeviceUpgradeConfirmView__currentModule", 
    "_UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes", 
    "_UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory", 
    "_UpgradableDeviceUpgradeConfirmView__initBalance", 
    "_UpgradableDeviceUpgradeConfirmView__isSubmitDisabled", 
    "_UpgradableDeviceUpgradeConfirmView__itemsCache", 
    "_UpgradableDeviceUpgradeConfirmView__onDeconstructed", 
    "_UpgradableDeviceUpgradeConfirmView__onMoneyUpdated", 
    "_UpgradableDeviceUpgradeConfirmView__optDevicesUpdated", 
    "_UpgradableDeviceUpgradeConfirmView__setUpgradeCost", 
    "_UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus", 
    "_UpgradableDeviceUpgradeConfirmView__upgradePrice", 
    "_UpgradableDeviceUpgradeConfirmView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_setResult", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__initBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__isSubmitDisabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canGetMoreCurrency"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__optDevicesUpdated

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__setUpgradeCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView._fillDeviceInfo

- Kind: function
- Signature: (modules, currentModule, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "modules", 
      "currentModule", 
      "viewModel"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView._getDowngradeInfo

- Kind: function
- Signature: (result, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "result", 
      "device"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView._getUpgradeInfo

- Kind: function
- Signature: (result, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "result", 
      "device"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/upgradable_device/UpgradeDeviceView.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView._logger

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

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.getKpiValueString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "kpi", 
      "value", 
      "addEnding"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.getSimpleTooltipFactory

- Kind: function
- Signature: (header=, body=, note=, alert=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "alert"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 2294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.initBalance

- Kind: function
- Signature: (balanceArray, currencies, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "balanceArray", 
      "currencies", 
      "itemsCache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/dialog_helpers/balance.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.showDeconstructionDeviceWindow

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addString (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.remove (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setString (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.CancelButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.ConfirmButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getBalance (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getBalanceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getCanGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getCurrentModuleIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getDeviceImg (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getDeviceName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getKpiItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getKpiItemsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.getPricesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setBalance (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setCanGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setCurrentModuleIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setDeviceImg (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setDeviceName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setKpiItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel.prices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DeviceUpgradeDialogModel — INHERITS → gui.impl.gen.view_models.views.dialogs.dialog_template_view_model.DialogTemplateViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.DialogTemplateView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.KpiItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__initBalance (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__isSubmitDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__optDevicesUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__setUpgradeCost (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView._setResult (Runtime class dictionary)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView.UpgradableDeviceUpgradeConfirmView — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.upgradable_device.UpgradeDeviceView — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:55Z | runtime_introspection | Read-only REPL inventory: 143 symbols and 138 relationships.
