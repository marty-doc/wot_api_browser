# gui.impl.lobby.collection.collection runtime API

- Module: gui.impl.lobby.collection.collection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:55:00Z
- Symbols: 208
- Resources: 0

## Runtime symbols

### gui.impl.lobby.collection.collection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACHIEVEMENTS_SOUND_SPACE", 
    "BattlePassCoinTooltipView", 
    "CollectionItemTooltipView", 
    "CollectionView", 
    "CollectionViewModel", 
    "CollectionWindow", 
    "EVENT_BUS_SCOPE", 
    "Group", 
    "ICollectionsSystemController", 
    "ItemModel", 
    "ItemState", 
    "PageBackgroundsModel", 
    "R", 
    "RewardInfoModel", 
    "RewardState", 
    "Sub", 
    "TabModel", 
    "ViewComponent", 
    "ViewStatus", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_INITIAL_PAGE", 
    "_logger", 
    "composeBonuses", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getCollectionsBonusPacker", 
    "getItemResKey", 
    "getShownNewItemsCount", 
    "isItemNew", 
    "isRewardNew", 
    "isTutorialCompleted", 
    "logging", 
    "makeImageID", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "setCollectionRenewSeen", 
    "setCollectionTutorialCompleted", 
    "setItemShown", 
    "setRewardShown", 
    "setShownNewItemsCount", 
    "showCollectionItemPreviewWindow", 
    "showHangar", 
    "typing"
  ]
}

### gui.impl.lobby.collection.collection.ACHIEVEMENTS_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.collection.collection.BattlePassCoinTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.collection.collection.BattlePassCoinTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.BattlePassCoinTooltipView"
}

### gui.impl.lobby.collection.collection.CollectionItemTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_CollectionItemTooltipView__collectionId", 
    "_CollectionItemTooltipView__collectionsSystem", 
    "_CollectionItemTooltipView__getDescription", 
    "_CollectionItemTooltipView__getImage", 
    "_CollectionItemTooltipView__isDetailed", 
    "_CollectionItemTooltipView__item", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.collection.collection.CollectionItemTooltipView._CollectionItemTooltipView__getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionItemTooltipView"
}

### gui.impl.lobby.collection.collection.CollectionItemTooltipView._CollectionItemTooltipView__getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionItemTooltipView"
}

### gui.impl.lobby.collection.collection.CollectionItemTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionItemTooltipView"
}

### gui.impl.lobby.collection.collection.CollectionItemTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.CollectionItemTooltipView"
}

### gui.impl.lobby.collection.collection.CollectionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_CollectionView__clearContent", 
    "_CollectionView__collectionsSystem", 
    "_CollectionView__fillItemModel", 
    "_CollectionView__fillItems", 
    "_CollectionView__fillPagesBackgrounds", 
    "_CollectionView__fillProgressInfo", 
    "_CollectionView__fillProgression", 
    "_CollectionView__fillRewardsInfo", 
    "_CollectionView__fillTabData", 
    "_CollectionView__fillTabModel", 
    "_CollectionView__fillTabs", 
    "_CollectionView__generateContentData", 
    "_CollectionView__getContent", 
    "_CollectionView__getItemState", 
    "_CollectionView__getRewardState", 
    "_CollectionView__hideWaiting", 
    "_CollectionView__onBalanceUpdated", 
    "_CollectionView__onClose", 
    "_CollectionView__onContentUpdated", 
    "_CollectionView__onFinishTutorial", 
    "_CollectionView__onOpenItemPreview", 
    "_CollectionView__onSetItemReceived", 
    "_CollectionView__onSetProgressItemsReceived", 
    "_CollectionView__onSetRewardReceived", 
    "_CollectionView__onSettingsChanged", 
    "_CollectionView__onTabSelected", 
    "_CollectionView__onViewLoaded", 
    "_CollectionView__showWaiting", 
    "_CollectionView__updateContentData", 
    "_CollectionView__updateCurrentNewItems", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "createToolTip", 
    "createToolTipContent", 
    "getContext", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__clearContent

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillItemModel

- Kind: method
- Signature: (self, item, itemModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillItems

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillPagesBackgrounds

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillProgressInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillProgression

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillRewardsInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabModel

- Kind: method
- Signature: (self, collectionId, tabModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__generateContentData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__getContent

- Kind: method
- Signature: (self, group, sub, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__getItemState

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__getRewardState

- Kind: method
- Signature: (self, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onBalanceUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onContentUpdated

- Kind: method
- Signature: (self, isOk, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onFinishTutorial

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onOpenItemPreview

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetItemReceived

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetProgressItemsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetRewardReceived

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onTabSelected

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onViewLoaded

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__showWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__updateContentData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__updateCurrentNewItems

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

### gui.impl.lobby.collection.collection.CollectionViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "_initialize", 
    "getBackButtonText", 
    "getCurrentCollection", 
    "getGeneralBackground", 
    "getIsCompleted", 
    "getIsError", 
    "getIsTutorial", 
    "getItems", 
    "getItemsType", 
    "getMaxItemsCount", 
    "getPage", 
    "getPagesBackgrounds", 
    "getPagesBackgroundsType", 
    "getPrevReceivedItemsCount", 
    "getReceivedItemsCount", 
    "getRewardsInfo", 
    "getRewardsInfoType", 
    "getTabs", 
    "getTabsType", 
    "onClose", 
    "onFinishTutorial", 
    "onOpenItemPreview", 
    "onPageChanged", 
    "onSetItemReceived", 
    "onSetProgressItemsReceived", 
    "onSetRewardReceived", 
    "onTabSelected", 
    "onViewLoaded", 
    "setBackButtonText", 
    "setCurrentCollection", 
    "setGeneralBackground", 
    "setIsCompleted", 
    "setIsError", 
    "setIsTutorial", 
    "setItems", 
    "setMaxItemsCount", 
    "setPage", 
    "setPagesBackgrounds", 
    "setPrevReceivedItemsCount", 
    "setReceivedItemsCount", 
    "setRewardsInfo", 
    "setTabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.collection.collection.CollectionViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getBackButtonText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getCurrentCollection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getGeneralBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getIsError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getIsTutorial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getMaxItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getPagesBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getPagesBackgroundsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getPrevReceivedItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getReceivedItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getRewardsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getRewardsInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setBackButtonText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setCurrentCollection

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setGeneralBackground

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setIsError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setIsTutorial

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setMaxItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setPage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setPagesBackgrounds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setPrevReceivedItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setReceivedItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setRewardsInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionViewModel.setTabs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

### gui.impl.lobby.collection.collection.CollectionWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.collection.collection.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.collection.collection.Group

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BG", 
    "ITEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collection.ItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getItemId", 
    "getReceivedImagePath", 
    "getState", 
    "getUnreceivedImagePath", 
    "setItemId", 
    "setReceivedImagePath", 
    "setState", 
    "setUnreceivedImagePath"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.collection.collection.ItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemModel.getItemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemModel.getReceivedImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemModel.getUnreceivedImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemModel.setItemId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemModel.setReceivedImagePath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemModel.setUnreceivedImagePath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

### gui.impl.lobby.collection.collection.ItemState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "NEW", 
    "RECEIVED", 
    "UNRECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.collection.collection.PageBackgroundsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getLogicalCircuit", 
    "getMain", 
    "setLogicalCircuit", 
    "setMain"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.collection.collection.PageBackgroundsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

### gui.impl.lobby.collection.collection.PageBackgroundsModel.getLogicalCircuit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

### gui.impl.lobby.collection.collection.PageBackgroundsModel.getMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

### gui.impl.lobby.collection.collection.PageBackgroundsModel.setLogicalCircuit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

### gui.impl.lobby.collection.collection.PageBackgroundsModel.setMain

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

### gui.impl.lobby.collection.collection.RewardInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getRequiredItemsCount", 
    "getRewards", 
    "getRewardsType", 
    "getState", 
    "setRequiredItemsCount", 
    "setRewards", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.collection.collection.RewardInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

### gui.impl.lobby.collection.collection.RewardInfoModel.getRequiredItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

### gui.impl.lobby.collection.collection.RewardInfoModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

### gui.impl.lobby.collection.collection.RewardInfoModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

### gui.impl.lobby.collection.collection.RewardInfoModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

### gui.impl.lobby.collection.collection.RewardInfoModel.setRequiredItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

### gui.impl.lobby.collection.collection.RewardInfoModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

### gui.impl.lobby.collection.collection.RewardInfoModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

### gui.impl.lobby.collection.collection.RewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "JUSTRECEIVED", 
    "RECEIVED", 
    "UNRECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.collection.collection.Sub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BP_10", 
    "BP_11", 
    "BP_12", 
    "ICON", 
    "LARGE", 
    "LARGEST", 
    "MEDIUM", 
    "RECEIVED", 
    "SMALL", 
    "SMALLEST", 
    "UNRECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.collection.collection.TabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCollectionName", 
    "getHasNewItems", 
    "setCollectionName", 
    "setHasNewItems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.collection.collection.TabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

### gui.impl.lobby.collection.collection.TabModel.getCollectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

### gui.impl.lobby.collection.collection.TabModel.getHasNewItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

### gui.impl.lobby.collection.collection.TabModel.setCollectionName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

### gui.impl.lobby.collection.collection.TabModel.setHasNewItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

### gui.impl.lobby.collection.collection.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.collection.collection.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.collection.collection.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.collection.collection.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

### gui.impl.lobby.collection.collection.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.collection.collection.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.collection.collection.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

### gui.impl.lobby.collection.collection._INITIAL_PAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.collection.collection._logger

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

### gui.impl.lobby.collection.collection.composeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.getCollectionsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.getItemResKey

- Kind: function
- Signature: (collectionId, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.getShownNewItemsCount

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.isItemNew

- Kind: function
- Signature: (collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.isRewardNew

- Kind: function
- Signature: (collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.isTutorialCompleted

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.makeImageID

- Kind: function
- Signature: (group, sub, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.setCollectionRenewSeen

- Kind: function
- Signature: (collectionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.setCollectionTutorialCompleted

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.setItemShown

- Kind: function
- Signature: (collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.setRewardShown

- Kind: function
- Signature: (collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.setShownNewItemsCount

- Kind: function
- Signature: (collectionId, itemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.showCollectionItemPreviewWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collection.showHangar

- Kind: function
- Signature: ()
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

- gui.impl.lobby.collection.collection.BattlePassCoinTooltipView — DECLARES_PROPERTY → gui.impl.lobby.collection.collection.BattlePassCoinTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.collection.BattlePassCoinTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionItemTooltipView._CollectionItemTooltipView__getDescription (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionItemTooltipView._CollectionItemTooltipView__getImage (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionItemTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView — DECLARES_PROPERTY → gui.impl.lobby.collection.collection.CollectionItemTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getBackButtonText (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getCurrentCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getGeneralBackground (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getIsCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getIsError (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getIsTutorial (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getMaxItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getPage (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getPagesBackgrounds (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getPagesBackgroundsType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getPrevReceivedItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getReceivedItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getRewardsInfo (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getRewardsInfoType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getTabs (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setBackButtonText (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setCurrentCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setGeneralBackground (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setIsCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setIsError (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setIsTutorial (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setMaxItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setPage (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setPagesBackgrounds (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setPrevReceivedItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setReceivedItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setRewardsInfo (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionViewModel.setTabs (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__clearContent (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillItemModel (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillPagesBackgrounds (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillProgressInfo (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillProgression (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillRewardsInfo (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabData (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabModel (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabs (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__generateContentData (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__getContent (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__getItemState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__getRewardState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__hideWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onBalanceUpdated (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onClose (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onContentUpdated (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onFinishTutorial (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onOpenItemPreview (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetItemReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetProgressItemsReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetRewardReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onTabSelected (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__onViewLoaded (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__showWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__updateContentData (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._CollectionView__updateCurrentNewItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._getEvents (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView.getContext (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_METHOD → gui.impl.lobby.collection.collection.CollectionView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView — DECLARES_PROPERTY → gui.impl.lobby.collection.collection.CollectionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.collection.CollectionView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.collection.collection.CollectionWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collection.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Group — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Group — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collection.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — DECLARES_PROPERTY → gui.impl.lobby.collection.collection.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.lobby.collection.collection.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel.getItemId (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel.getReceivedImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel.getState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel.getUnreceivedImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel.setItemId (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel.setReceivedImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel.setState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.ItemModel.setUnreceivedImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ItemState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.collection.collection.PageBackgroundsModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.PageBackgroundsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.PageBackgroundsModel.getLogicalCircuit (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.PageBackgroundsModel.getMain (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.PageBackgroundsModel.setLogicalCircuit (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.PageBackgroundsModel.setMain (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.RewardInfoModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.RewardInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.RewardInfoModel.getRequiredItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.RewardInfoModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.RewardInfoModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.RewardInfoModel.getState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.RewardInfoModel.setRequiredItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.RewardInfoModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.RewardInfoModel.setState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.RewardState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Sub — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Sub — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.collection.collection.TabModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.TabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.TabModel.getCollectionName (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.TabModel.getHasNewItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.TabModel.setCollectionName (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel — DECLARES_METHOD → gui.impl.lobby.collection.collection.TabModel.setHasNewItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_METHOD → gui.impl.lobby.collection.collection.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.collection.collection.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.collection.collection.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.collection.collection.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.collection.collection.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — DECLARES_METHOD → gui.impl.lobby.collection.collection.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.collection.collection.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_METHOD → gui.impl.lobby.collection.collection.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_METHOD → gui.impl.lobby.collection.collection.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_METHOD → gui.impl.lobby.collection.collection.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_METHOD → gui.impl.lobby.collection.collection.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_METHOD → gui.impl.lobby.collection.collection.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_METHOD → gui.impl.lobby.collection.collection.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_METHOD → gui.impl.lobby.collection.collection.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.collection.collection.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.collection.collection.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.collection.collection.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.collection.collection.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.collection.collection — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.collection.collection — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.collection.collection — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.collection.collection — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.collection.collection — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.collection.collection — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:00Z | runtime_introspection | Read-only REPL inventory: 208 symbols and 194 relationships.
