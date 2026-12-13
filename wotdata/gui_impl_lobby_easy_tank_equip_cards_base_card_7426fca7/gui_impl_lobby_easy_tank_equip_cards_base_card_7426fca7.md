# gui.impl.lobby.easy_tank_equip.cards.base_card runtime API

- Module: gui.impl.lobby.easy_tank_equip.cards.base_card
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:56Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.cards.base_card

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseCard", 
    "BasePreset", 
    "EasyTankEquipBuyPriceModelBuilder", 
    "PresetModel", 
    "PriceModelBuilder", 
    "SubModelPresenter", 
    "replaceNoneKwargsModel", 
    "typing"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseCard__fillPresetsModels", 
    "_BaseCard__fillProposalModel", 
    "_getEvents", 
    "_getPreset", 
    "_onPresetsUpdated", 
    "_onPricesUpdated", 
    "_onSelect", 
    "_onSwitchPreset", 
    "finalize", 
    "initialize", 
    "updateModel", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._BaseCard__fillPresetsModels

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._BaseCard__fillProposalModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onPresetsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onPricesUpdated

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onSwitchPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "fillPresetModel", 
    "fillSlotInfoModel", 
    "getPresetModel", 
    "updatePresetModelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.fillSlotInfoModel

- Kind: method
- Signature: (cls, model, slotInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.updatePresetModelPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCurrencyIterator"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator

- Kind: method
- Signature: (cls, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDisableReason", 
    "getInstalled", 
    "getInstalledItemsCount", 
    "getPriceType", 
    "getStoredItemsCount", 
    "price", 
    "setDisableReason", 
    "setInstalled", 
    "setInstalledItemsCount", 
    "setStoredItemsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getDisableReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getInstalledItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getStoredItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setDisableReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setInstalled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setInstalledItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setStoredItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_getCurrencyIterator", 
    "clearPriceModel", 
    "fillPriceItemModel", 
    "fillPriceModel", 
    "fillPriceModelByItemPrice", 
    "getPriceModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder._getCurrencyIterator

- Kind: method
- Signature: (cls, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.clearPriceModel

- Kind: method
- Signature: (cls, priceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceModelByItemPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.getPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter"
}

### gui.impl.lobby.easy_tank_equip.cards.base_card.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.fillSlotInfoModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset.updatePresetModelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.EasyTankEquipBuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getDisableReason (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getInstalledItemsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.getStoredItemsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setDisableReason (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setInstalledItemsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.setStoredItemsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel.price (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PresetModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.PriceModelBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.base_card.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.base_card — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:30Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 55 relationships.
