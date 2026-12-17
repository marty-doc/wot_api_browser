# gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel runtime API

- Module: gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:50Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseDealPanel", 
    "Currency", 
    "EasyTankEquipBottomContent", 
    "EasyTankEquipBuyPriceModelBuilder", 
    "EasyTankEquipDealPanel", 
    "ProposalType", 
    "SubModelPresenter", 
    "TYPE_CHECKING", 
    "ZERO_MONEY", 
    "canBuyWithGoldExchange"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prices", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.removeItem

- Kind: method
- Signature: (cls, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.updateAutoRenewalState

- Kind: method
- Signature: (cls, interactor, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "interactor", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "items", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EasyTankEquipBottomContent__getSelectedPresets", 
    "finalize", 
    "getTotalPrice", 
    "initialize", 
    "update", 
    "updatePrices"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent._EasyTankEquipBottomContent__getSelectedPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.getTotalPrice

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.updatePrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getCurrencyIterator"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator

- Kind: method
- Signature: (cls, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "price"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_buy_price_builder.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DEFAULT_PRICES", 
    "_DEF_PRICE", 
    "_DISCOUNT", 
    "_IN_TANK", 
    "_KITS", 
    "_fillDealPanelPrice", 
    "_prices", 
    "_updateDisabled", 
    "addItem", 
    "getTotalPrice", 
    "updateDealPanelPrice", 
    "updatePrices"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel._fillDealPanelPrice

- Kind: method
- Signature: (cls, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prices", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.getTotalPrice

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, presets, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "presets", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.updatePrices

- Kind: method
- Signature: (cls, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.ProposalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONSUMABLES", 
    "CREW", 
    "NONE", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.canBuyWithGoldExchange

- Kind: function
- Signature: (price, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "price", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 86, 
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

- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.BaseDealPanel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent._EasyTankEquipBottomContent__getSelectedPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent.updatePrices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBottomContent — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipBuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel._fillDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel.updatePrices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.EasyTankEquipDealPanel — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.ProposalType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_deal_panel.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:50Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 41 relationships.
