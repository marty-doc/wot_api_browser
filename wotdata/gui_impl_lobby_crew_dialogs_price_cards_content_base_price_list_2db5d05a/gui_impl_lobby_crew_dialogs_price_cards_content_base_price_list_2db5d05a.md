# gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list runtime API

- Module: gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:31Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BasePriceList", 
    "CACHE_SYNC_REASON", 
    "CardState", 
    "Event", 
    "GOLD_OPERATION", 
    "IItemsCache", 
    "PriceCardModel", 
    "PriceListModel", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "ViewImpl", 
    "convertMoneyToTuple", 
    "createBackportTooltipContent", 
    "dependency", 
    "getRetrainCost", 
    "isAllRetrainOperationFree", 
    "packPriceList", 
    "typing"
  ]
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_BasePriceList__getMaxTmanSkillEfficiencyForEachOperation", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_deselectCurrentCard", 
    "_fillPrices", 
    "_fillViewModel", 
    "_getCallbacks", 
    "_getCard", 
    "_getEvents", 
    "_getPriceData", 
    "_itemsCache", 
    "_onCacheResync", 
    "_onCardClick", 
    "_onConsumeWalletUpdate", 
    "_onCreditsUpdate", 
    "_onGoldUpdate", 
    "_onLoading", 
    "_onPriceSelect", 
    "_onTankmanChanged", 
    "_priceData", 
    "_priceListPacker", 
    "_retrainCost", 
    "_selectCard", 
    "_selectedCardIndex", 
    "_updateViewModel", 
    "createToolTipContent", 
    "getOperationUselessInfo", 
    "onPriceChange", 
    "selectedOperationData", 
    "selectedPriceData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._BasePriceList__getMaxTmanSkillEfficiencyForEachOperation

- Kind: method
- Signature: (self, cost, tankman, isRoleChanging, isOperationDisable, isMassRetrain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._deselectCurrentCard

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._fillPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._getCard

- Kind: method
- Signature: (vm, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._getPriceData

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onCacheResync

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onCardClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onConsumeWalletUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onCreditsUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onGoldUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onPriceSelect

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onTankmanChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._priceListPacker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._selectCard

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.getOperationUselessInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.selectedOperationData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.selectedPriceData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.CardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.GOLD_OPERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "cardTooltip", 
    "getCardState", 
    "getCardTooltipType", 
    "getCardType", 
    "getDescription", 
    "getIcon", 
    "getId", 
    "getKwargs", 
    "getPriceList", 
    "getPriceListType", 
    "getPriceTooltipType", 
    "getPriceType", 
    "getSelectedOptionIdx", 
    "getTitle", 
    "price", 
    "priceTooltip", 
    "setCardState", 
    "setCardType", 
    "setDescription", 
    "setIcon", 
    "setId", 
    "setKwargs", 
    "setPriceList", 
    "setSelectedOptionIdx", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.cardTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getCardState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getCardTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getCardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getKwargs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getPriceList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getPriceListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getPriceTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getSelectedOptionIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.priceTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setCardState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setCardType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setKwargs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setPriceList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setSelectedOptionIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getCardsList", 
    "getCardsListType", 
    "onCardClick", 
    "onPriceSelect", 
    "setCardsList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel.getCardsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel.getCardsListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel.setCardsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl"
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.convertMoneyToTuple

- Kind: function
- Signature: (money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.createBackportTooltipContent

- Kind: function
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.getRetrainCost

- Kind: function
- Signature: (tankmanCost, opts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.isAllRetrainOperationFree

- Kind: function
- Signature: (tmanDescr, retrainCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.packPriceList

- Kind: function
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

- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._BasePriceList__getMaxTmanSkillEfficiencyForEachOperation (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._deselectCurrentCard (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._fillPrices (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._getCard (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._getPriceData (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onCardClick (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onConsumeWalletUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onCreditsUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onGoldUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onPriceSelect (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._onTankmanChanged (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._selectCard (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.getOperationUselessInfo (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList._priceListPacker (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.selectedOperationData (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.selectedPriceData (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.CardState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getCardState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getCardTooltipType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getCardType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getKwargs (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getPriceList (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getPriceListType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getPriceTooltipType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getSelectedOptionIdx (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setCardState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setCardType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setKwargs (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setPriceList (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setSelectedOptionIdx (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.cardTooltip (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.price (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel.priceTooltip (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceCardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel.getCardsList (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel.getCardsListType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel.setCardsList (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.PriceListModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:31Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 88 relationships.
