# gui.impl.lobby.battle_pass.trophy_device_confirm_view runtime API

- Module: gui.impl.lobby.battle_pass.trophy_device_confirm_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:47Z
- Symbols: 114
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.trophy_device_confirm_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CommonBalanceContent", 
    "Currency", 
    "DialogButtons", 
    "DialogContent", 
    "DialogPresets", 
    "DialogPricesContent", 
    "DialogWindow", 
    "IAppLoader", 
    "IItemsCache", 
    "IWalletController", 
    "R", 
    "STORE_CONSTANTS", 
    "TrophyDeviceConfirmBonusModel", 
    "TrophyDeviceConfirmDialogModel", 
    "TrophyDeviceUpgradeConfirmDialogContent", 
    "TrophyDeviceUpgradeConfirmView", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getKpiValueString", 
    "logging"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_CommonBalanceContent__CURRENCY_FORMATTER", 
    "_CommonBalanceContent__SPECIAL_TOOLTIPS", 
    "_CommonBalanceContent__itemsCache", 
    "_CommonBalanceContent__modelManager", 
    "_CommonBalanceContent__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/common_balance_content.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/common_balance_content.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/common_balance_content.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency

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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogButtons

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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPresets

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "BUY_BATTLE_PASS", 
    "CUSTOMIZATION_INSTALL_BOUND", 
    "DEFAULT", 
    "ERROR", 
    "INFO", 
    "MAPS_BLACKLIST", 
    "QUIT_GAME", 
    "TROPHY_DEVICE_UPGRADE", 
    "WARNING", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPresets._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPresets", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/dialog_presets.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_DialogPricesContent__iconAdditionalCost", 
    "_DialogPricesContent__iconMainCost", 
    "_DialogPricesContent__labelAdditionalCost", 
    "_DialogPricesContent__labelMainCost", 
    "_DialogPricesContent__labelTotalCost", 
    "_DialogPricesContent__totalCost", 
    "_DialogPricesContent__valueAdditionalCost", 
    "_DialogPricesContent__valueMainCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createToolTipContent", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/prices_content.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent.setData

- Kind: method
- Signature: (self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "valueMainCost", 
      "iconMainCost", 
      "labelMainCost", 
      "valueAdditionalCost", 
      "iconAdditionalCost", 
      "labelAdditionalCost", 
      "totalCost", 
      "labelTotalCost"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/prices_content.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "name", 
      "label", 
      "isFocused", 
      "invalidateAll", 
      "isEnabled", 
      "soundDown", 
      "rawLabel", 
      "tooltipHeader", 
      "tooltipBody"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False", 
      "False", 
      "True", 
      "", 
      "", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._getButton

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._onButtonClick

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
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
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._removeAllButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setAnimationHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setButtonEnabled

- Kind: method
- Signature: (self, buttonName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buttonName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setIconHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setPreset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setShowSoundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow.bottomContentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow.contentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader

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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache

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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.STORE_CONSTANTS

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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getBaseValue", 
    "getKpiName", 
    "getUpgradedValue", 
    "setBaseValue", 
    "setKpiName", 
    "setUpgradedValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.getBaseValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.getKpiName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.getUpgradedValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.setBaseValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.setKpiName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.setUpgradedValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getCredits", 
    "getTrophyBasicImg", 
    "getTrophyBasicName", 
    "setBonuses", 
    "setCredits", 
    "setTrophyBasicImg", 
    "setTrophyBasicName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.getCredits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.getTrophyBasicImg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.getTrophyBasicName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.setCredits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.setTrophyBasicImg

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.setTrophyBasicName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_dialog_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmDialogContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TrophyDeviceUpgradeConfirmDialogContent__itemsCache", 
    "_TrophyDeviceUpgradeConfirmDialogContent__strValueKPI", 
    "_TrophyDeviceUpgradeConfirmDialogContent__trophyBasicModule", 
    "_TrophyDeviceUpgradeConfirmDialogContent__trophyUpgadedModule", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmDialogContent._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmDialogContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_TrophyDeviceUpgradeConfirmView__appLoader", 
    "_TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade", 
    "_TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip", 
    "_TrophyDeviceUpgradeConfirmView__goldOperationsEnabled", 
    "_TrophyDeviceUpgradeConfirmView__itemsCache", 
    "_TrophyDeviceUpgradeConfirmView__onMoneyUpdated", 
    "_TrophyDeviceUpgradeConfirmView__onWalletStatusChanged", 
    "_TrophyDeviceUpgradeConfirmView__setUpgradeCost", 
    "_TrophyDeviceUpgradeConfirmView__trophyBasicModule", 
    "_TrophyDeviceUpgradeConfirmView__upgradePrice", 
    "_TrophyDeviceUpgradeConfirmView__wallet", 
    "_finalize", 
    "_getResultData", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip

- Kind: method
- Signature: (self, canUpgrade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canUpgrade"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onWalletStatusChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__setUpgradeCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/trophy_device_confirm_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings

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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings", 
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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.trophy_device_confirm_view._logger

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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.g_clientUpdateManager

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

### gui.impl.lobby.battle_pass.trophy_device_confirm_view.getKpiValueString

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.CommonBalanceContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPresets — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPresets._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPresets — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent.setData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogPricesContent — INHERITS → gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow.wait (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.DialogWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.getBaseValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.getKpiName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.getUpgradedValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.setBaseValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.setKpiName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel.setUpgradedValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmBonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.getCredits (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.getTrophyBasicImg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.getTrophyBasicName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.setCredits (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.setTrophyBasicImg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel.setTrophyBasicName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceConfirmDialogModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmDialogContent — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmDialogContent._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmDialogContent — INHERITS → gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__setUpgradeCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._getResultData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.TrophyDeviceUpgradeConfirmView — INHERITS → gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.trophy_device_confirm_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:47Z | runtime_introspection | Read-only REPL inventory: 114 symbols and 114 relationships.
