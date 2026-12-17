# open_bundle.gui.shared.gui_items.processors.processors runtime API

- Module: open_bundle.gui.shared.gui_items.processors.processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:43Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### open_bundle.gui.shared.gui_items.processors.processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BigWorld", 
    "Currency", 
    "GFNotificationTemplates", 
    "IAchievements20EarningController", 
    "IGuiLoader", 
    "IOpenBundleController", 
    "MessageConfirmator", 
    "Money", 
    "NotificationPriorityLevel", 
    "OpenBundleAchievesFormatter", 
    "ProcessNextStepProcessor", 
    "Processor", 
    "R", 
    "SystemMessages", 
    "TimeFormatter", 
    "ZERO_MONEY", 
    "_ProcessNextStepConfirmator", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getServerUTCTime", 
    "getTextResource", 
    "makeError", 
    "makeLocalServerTime", 
    "partial", 
    "plugins", 
    "pushGFNotification", 
    "viewvalues"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.Currency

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

### open_bundle.gui.shared.gui_items.processors.processors.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency", 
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

### open_bundle.gui.shared.gui_items.processors.processors.GFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator._makeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Money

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

### open_bundle.gui.shared.gui_items.processors.processors.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

### open_bundle.gui.shared.gui_items.processors.processors.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money", 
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

### open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BULLET", 
    "_processTankmanToken", 
    "_processTokens", 
    "formatData", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTankmanToken

- Kind: method
- Signature: (cls, tokenName, tokenData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenName", 
      "tokenData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/messenger/formatters/service_channel.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/messenger/formatters/service_channel.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/messenger/formatters/service_channel.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True", 
      "True"
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/messenger/formatters/service_channel.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ProcessNextStepProcessor__achievements", 
    "_ProcessNextStepProcessor__getCompensationValue", 
    "_ProcessNextStepProcessor__giuLoader", 
    "_ProcessNextStepProcessor__openBundle", 
    "_ProcessNextStepProcessor__preformatCompensationValue", 
    "_ProcessNextStepProcessor__pushCommonNotification", 
    "_ProcessNextStepProcessor__pushUnicNotification", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__getCompensationValue

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__preformatCompensationValue

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushCommonNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "cellRewards"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushUnicNotification

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor", 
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
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "baseHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_confirm", 
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._gfMakeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.getTextResource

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

### open_bundle.gui.shared.gui_items.processors.processors.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "serverTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.shared.gui_items.processors.processors.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.shared.gui_items.processors.processors.pushGFNotification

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

### open_bundle.gui.shared.gui_items.processors.processors.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.gui.shared.gui_items.processors.processors.Currency — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Currency.convertExternal (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyExternalName (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyInternalName (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.pause (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.resume (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.fini (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.init (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.entitiesFactory (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.formatters (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.layoutManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.resourceManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.scale (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.systemLocale (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.tutorial (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.uiLogger (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.windowsManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator._makeMeta (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money._Money__convert (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money._copy (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money._setValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.apply (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.copy (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.exchange (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.extractMoneyDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.get (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getCurrency (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getNegative (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getPositive (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getSetCurrencies (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getShortage (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.getSignValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.hasMoney (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.isCompound (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.isDefined (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.isSet (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.items (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.iterallitems (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.iteritems (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.makeFrom (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.makeMoney (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.replace (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.replaceAll (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toAbs (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toDictsList (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toMoneyTuple (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toNonNegative (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Money.toSignDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.bpcoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.credits (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.crystal (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.currencies (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.equipCoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.eventCoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — DECLARES_PROPERTY → open_bundle.gui.shared.gui_items.processors.processors.Money.gold (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTankmanToken (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTokens (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatData (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__getCompensationValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__preformatCompensationValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushCommonNotification (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushUnicNotification (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._errorHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._successHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__confirm (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__validate (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._errorHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._response (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor._successHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugin (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugins (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor.getPluginsByType (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.Processor.request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._confirm (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator — DECLARES_METHOD → open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._gfMakeMeta (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → BigWorld (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:43Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 130 relationships.
