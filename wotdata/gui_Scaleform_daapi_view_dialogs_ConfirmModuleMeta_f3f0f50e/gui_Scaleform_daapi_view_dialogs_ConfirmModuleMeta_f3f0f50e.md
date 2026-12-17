# gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta runtime API

- Module: gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:52Z
- Symbols: 114
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_TOOLTIPS_TYPE", 
    "BuyModuleMeta", 
    "ConfirmModuleMeta", 
    "Currency", 
    "CurrencyCollection", 
    "DIALOGS", 
    "Event", 
    "IDialogMeta", 
    "LocalSellModuleMeta", 
    "MAX_ITEMS_FOR_OPERATION", 
    "MONEY_UNDEFINED", 
    "ModuleBuyer", 
    "ModuleSeller", 
    "Money", 
    "ScopeTemplates", 
    "SellModuleMeta", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "events", 
    "g_clientUpdateManager", 
    "i18n", 
    "math", 
    "old_div", 
    "packActionTooltipData"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ACTION_TOOLTIPS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AMMO", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "ECONOMICS", 
    "EMBLEMS", 
    "ITEM", 
    "RENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BuyModuleMeta__getMaxCount", 
    "_BuyModuleMeta__onStatsChanged", 
    "destroy", 
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getMaxAvailableItemsCount", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta._BuyModuleMeta__getMaxCount

- Kind: method
- Signature: (self, module, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "module", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta._BuyModuleMeta__onStatsChanged

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getActionVO

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getActualPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getDefaultPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getDefaultValue

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getMaxAvailableItemsCount

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.submit

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "destroy", 
    "getActionVO", 
    "getActualPrices", 
    "getCancelButtonLabel", 
    "getCurrency", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getEventType", 
    "getMaxAvailableItemsCount", 
    "getSubmitButtonLabel", 
    "getTitle", 
    "getTypeCompDescr", 
    "getViewScopeType", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getActionVO

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getActualPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getCancelButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getCurrency

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getDefaultPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getDefaultValue

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getMaxAvailableItemsCount

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getSubmitButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getTypeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.submit

- Kind: method
- Signature: (self, item, count, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency", 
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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency", 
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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency", 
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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "copy", 
    "get", 
    "items", 
    "iteritems", 
    "replace", 
    "replaceAll", 
    "toDict"
  ], 
  "bases": [
    "gui.shared.money.CurrencyCollection"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.get

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1122, 
  "attribute_names": [
    "ACCOUNTCOMPLETION_ACCOUNTALREADYHASEMAIL", 
    "ACCOUNTCOMPLETION_ACTIVATE_BUTTON", 
    "ACCOUNTCOMPLETION_ACTIVATE_COUNTDOWNTEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_ENTERCREDENTIALSAGAIN", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYDIED", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYERROR", 
    "ACCOUNTCOMPLETION_ACTIVATE_MISSPELL", 
    "ACCOUNTCOMPLETION_ACTIVATE_TEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_TITLE", 
    "ACCOUNTCOMPLETION_ACTIVATE_TOOMANYINCORRECTTRIES", 
    "ACCOUNTCOMPLETION_ADD", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_SUBTITLE", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_TITLE", 
    "ACCOUNTCOMPLETION_CANCEL", 
    "ACCOUNTCOMPLETION_EMAILALREADYTAKEN", 
    "ACCOUNTCOMPLETION_EMAILFORBIDDEN", 
    "ACCOUNTCOMPLETION_EMAILISTOOLONG", 
    "ACCOUNTCOMPLETION_EMAILISTOOSHORT", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_TITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ERROR_CODEALREADYSENT", 
    "ACCOUNTCOMPLETION_EMAILPROVIDERBANNED", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRY", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRYHEADER", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDNAME", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDPLACEHOLDER", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLE", 
    "ACCOUNTCOMPLETION_ERRORISWRONG", 
    "ACCOUNTCOMPLETION_LATER", 
    "ACCOUNTCOMPLETION_REWARDSTITLE", 
    "ACCOUNTCOMPLETION_SUBMIT", 
    "ACCOUNTCOMPLETION_WAITING_QUEUE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLETIMED", 
    "ALL_ENUM", 
    "BARRACKSEXPANDNOTENOUGHMONEY_CANCEL", 
    "BARRACKSEXPANDNOTENOUGHMONEY_MESSAGE", 
    "BARRACKSEXPANDNOTENOUGHMONEY_SUBMIT", 
    "BARRACKSEXPANDNOTENOUGHMONEY_TITLE", 
    "BARRACKSEXPAND_CANCEL", 
    "BARRACKSEXPAND_MESSAGE", 
    "BARRACKSEXPAND_SUBMIT", 
    "BARRACKSEXPAND_TITLE", 
    "BATTLEROYALE_PREBATTLE_CANCEL", 
    "BATTLEROYALE_PREBATTLE_MESSAGE", 
    "BATTLEROYALE_PREBATTLE_SUBMIT", 
    "BATTLEROYALE_PREBATTLE_TITLE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_TITLE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_TITLE", 
    "BUYCONFIRMATION_CANCEL", 
    "BUYCONFIRMATION_MESSAGE", 
    "BUYCONFIRMATION_MESSAGECOMBINE", 
    "BUYCONFIRMATION_STRINGEQUIPMENT_SUBMIT", 
    "BUYCONFIRMATION_SUBMIT", 
    "BUYCONFIRMATION_TITLE", 
    "BUYINSTALLCONFIRMATION_CANCEL", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_HIGHLIGHTENTEXT", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_POSTFIX", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_PREFIX", 
    "BUYINSTALLCONFIRMATION_MESSAGE", 
    "BUYINSTALLCONFIRMATION_MESSAGECOMBINE", 
    "BUYINSTALLCONFIRMATION_SUBMIT", 
    "BUYINSTALLCONFIRMATION_TITLE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_CANCEL", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_MESSAGE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_SUBMIT", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_TITLE", 
    "BUYSLOTCONFIRMATION_CANCEL", 
    "BUYSLOTCONFIRMATION_MESSAGE", 
    "BUYSLOTCONFIRMATION_SUBMIT", 
    "BUYSLOTCONFIRMATION_TITLE", 
    "BUYSLOTNOTENOUGH_CREDITS_CANCEL", 
    "BUYSLOTNOTENOUGH_CREDITS_MESSAGE", 
    "BUYSLOTNOTENOUGH_CREDITS_SUBMIT", 
    "BUYSLOTNOTENOUGH_CREDITS_TITLE", 
    "BUYSLOTNOTENOUGH_GOLD_CANCEL", 
    "BUYSLOTNOTENOUGH_GOLD_MESSAGE", 
    "BUYSLOTNOTENOUGH_GOLD_SUBMIT", 
    "BUYSLOTNOTENOUGH_GOLD_TITLE", 
    "BUYSLOTSHOPCONFIRMATION_CANCEL", 
    "BUYSLOTSHOPCONFIRMATION_MESSAGECOMBINE", 
    "BUYSLOTSHOPCONFIRMATION_SUBMIT", 
    "BUYSLOTSHOPCONFIRMATION_TITLE", 
    "BUYSLOT_HANGARSLOT_HEADER", 
    "BUYVEHICLEWINDOW_AMMOCHECKBOX", 
    "BUYVEHICLEWINDOW_CANCELBTN", 
    "BUYVEHICLEWINDOW_CREWINVEHICLE", 
    "BUYVEHICLEWINDOW_FREERENTSLOT", 
    "BUYVEHICLEWINDOW_FULLAMMO", 
    "BUYVEHICLEWINDOW_NOTEMPTYAMMO", 
    "BUYVEHICLEWINDOW_PRICELABEL", 
    "BUYVEHICLEWINDOW_SLOTCHECKBOX", 
    "BUYVEHICLEWINDOW_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TABS_BUY", 
    "BUYVEHICLEWINDOW_TABS_TRADE", 
    "BUYVEHICLEWINDOW_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TANKMENLABEL", 
    "BUYVEHICLEWINDOW_TANKMENTOTALLABEL", 
    "BUYVEHICLEWINDOW_TITLE", 
    "BUYVEHICLEWINDOW_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_CANCELBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_ERRORMESSAGE", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_QUESTION", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_NOVEHICLES", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_SAVING", 
    "BUYVEHICLEWINDOW_TRADEIN_PRICELABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_STUDYLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TRADEIN_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_VEHICLE_CHOOSE", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING_CHOOSE", 
    "BUYVEHICLEWINDOW_WARNING", 
    "CHALLENGE_MISSIONS_ACTIVATION_CANCEL", 
    "CHALLENGE_MISSIONS_ACTIVATION_CONFIRM", 
    "CHALLENGE_MISSIONS_ACTIVATION_DESCRIPTION", 
    "CHALLENGE_MISSIONS_ACTIVATION_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_CANCEL", 
    "CHALLENGE_MISSIONS_RESTART_CONFIRM", 
    "CHALLENGE_MISSIONS_RESTART_DESCRIPTION", 
    "CHALLENGE_MISSIONS_RESTART_FREE_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_PAID_TITLE", 
    "CHALLENGE_MISSIONS_SURRENDER_CANCEL", 
    "CHALLENGE_MISSIONS_SURRENDER_CONFIRM", 
    "CHALLENGE_MISSIONS_SURRENDER_DESCRIPTION", 
    "CHALLENGE_MISSIONS_SURRENDER_TITLE", 
    "CHANGEGRAPHICS_CANCEL", 
    "CHANGEGRAPHICS_MESSAGE", 
    "CHANGEGRAPHICS_SUBMIT", 
    "CHANGEGRAPHICS_TITLE", 
    "CHANGEPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEPERIPHERY_CANCEL", 
    "CHANGEPERIPHERY_MESSAGE", 
    "CHANGEPERIPHERY_SUBMIT", 
    "CHANGEPERIPHERY_TITLE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEROAMINGPERIPHERY_CANCEL", 
    "CHANGEROAMINGPERIPHERY_MESSAGE", 
    "CHANGEROAMINGPERIPHERY_SUBMIT", 
    "CHANGEROAMINGPERIPHERY_TITLE", 
    "CLANCONFIRMJOINING_CANCEL", 
    "CLANCONFIRMJOINING_MESSAGE", 
    "CLANCONFIRMJOINING_MESSAGE_CLANEXIT", 
    "CLANCONFIRMJOINING_MESSAGE_CLANNAME", 
    "CLANCONFIRMJOINING_SUBMIT", 
    "CLANCONFIRMJOINING_TITLE", 
    "CLAN_DATA_NOT_AVAILABLE_CANCEL", 
    "CLAN_DATA_NOT_AVAILABLE_MESSAGE", 
    "CLAN_DATA_NOT_AVAILABLE_TITLE", 
    "COMMON_CANCEL", 
    "COMMON_CONFIRM_CANCEL", 
    "COMMON_CONFIRM_SUBMIT", 
    "COMMON_COST", 
    "COMMON_ERROR_CANCEL", 
    "COMMON_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALL_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALL_TITLE", 
    "CONFIRMBUYANDINSTALL_CANCEL", 
    "CONFIRMBUYANDINSTALL_DEPOTMESSAGE", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_AMOUNT", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_BODY", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDS

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/DIALOGS.py", 
    "first_line": 2255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS.vehicleselldialog_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/DIALOGS.py", 
    "first_line": 2245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getEventType", 
    "getViewScopeType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.MAX_ITEMS_FOR_OPERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getItemCurrencyAndPrice", 
    "_getOpPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getItemCurrencyAndPrice

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getMaxAvailableItemsCount", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getActionVO

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getActualPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getDefaultPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getDefaultValue

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getMaxAvailableItemsCount

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.submit

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_adisp_process__hideWaiting", 
    "_adisp_process__nextWaiting", 
    "_adisp_process__stepCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__nextWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__stepCallback

- Kind: method
- Signature: (self, isStop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.packActionTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "actionType", 
      "key", 
      "isBuying", 
      "price", 
      "oldPrice", 
      "altPrice", 
      "oldAltPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.money.Money>", 
      "<default:gui.shared.money.Money>"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/formatters.py", 
    "first_line": 693, 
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

- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ACTION_TOOLTIPS_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta._BuyModuleMeta__getMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta._BuyModuleMeta__onStatsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getCancelButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getSubmitButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getTypeCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.IDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection — INHERITS → gui.shared.money.CurrencyCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getItemCurrencyAndPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getOpPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getSysMsgType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer — INHERITS → gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._getOpPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller — INHERITS → gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:52Z | runtime_introspection | Read-only REPL inventory: 114 symbols and 116 relationships.
