# gui.impl.lobby.common.selectable_reward_base runtime API

- Module: gui.impl.lobby.common.selectable_reward_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:26Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.selectable_reward_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "OrderedDict", 
    "R", 
    "SelectableRewardBase", 
    "SelectableRewardBaseModel", 
    "SelectableRewardItemModel", 
    "SelectableRewardManager", 
    "SelectableRewardTabModel", 
    "SelectedRewardsTooltipView", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "getDefaultBonusPacker", 
    "iteritems", 
    "itervalues", 
    "listvalues", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.OrderedDict"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "_SelectableRewardBase__addItemToOrder", 
    "_SelectableRewardBase__cart", 
    "_SelectableRewardBase__checkTabLimit", 
    "_SelectableRewardBase__createReward", 
    "_SelectableRewardBase__fillRewards", 
    "_SelectableRewardBase__fillTabs", 
    "_SelectableRewardBase__getName", 
    "_SelectableRewardBase__getTotalCount", 
    "_SelectableRewardBase__getTotalTabCount", 
    "_SelectableRewardBase__prepareRewardsData", 
    "_SelectableRewardBase__processRewards", 
    "_SelectableRewardBase__processTabs", 
    "_SelectableRewardBase__selectTab", 
    "_SelectableRewardBase__selectableRewards", 
    "_SelectableRewardBase__selectedTab", 
    "_SelectableRewardBase__tabs", 
    "_SelectableRewardBase__updateReward", 
    "_SelectableRewardBase__updateRewardViewModel", 
    "_SelectableRewardBase__updateRewardsState", 
    "_SelectableRewardBase__updateTabViewModel", 
    "_SelectableRewardBase__updateTotalCount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCart", 
    "_getDefaultTab", 
    "_getItemsSortKey", 
    "_getReceivedRewards", 
    "_getRewardType", 
    "_getRewardsInCartCount", 
    "_getTabs", 
    "_getTypesSortKey", 
    "_helper", 
    "_initialize", 
    "_iterSelectableBonus", 
    "_makeOrder", 
    "_onCloseClick", 
    "_onLoading", 
    "_onOkClick", 
    "_onRewardAdd", 
    "_onRewardReduce", 
    "_onTabClick", 
    "_packer", 
    "_processReceivedRewards", 
    "_setCart", 
    "_setTabs", 
    "_sortCart", 
    "_sortContent", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__addItemToOrder

- Kind: method
- Signature: (cls, order, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__checkTabLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__createReward

- Kind: method
- Signature: (self, rewards, rewardName, gift, giftID, selectableReward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__fillRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__fillTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__getName

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__getTotalTabCount

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__prepareRewardsData

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__processRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__processTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__selectTab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateReward

- Kind: method
- Signature: (rewards, rewardName, gift, giftID, selectableReward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateRewardViewModel

- Kind: method
- Signature: (self, rewardName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateRewardsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateTabViewModel

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getCart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getItemsSortKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getReceivedRewards

- Kind: method
- Signature: (self, rewardName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getRewardType

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getRewardsInCartCount

- Kind: method
- Signature: (self, rewardName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getTypesSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._iterSelectableBonus

- Kind: method
- Signature: (self, cart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._makeOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onCloseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onOkClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onRewardAdd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onRewardReduce

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onTabClick

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._processReceivedRewards

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._setCart

- Kind: method
- Signature: (self, cart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._setTabs

- Kind: method
- Signature: (self, tabs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._sortCart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._sortContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getSelectableRewardModelType", 
    "selectableRewardModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel.getSelectableRewardModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel.selectableRewardModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "STATE_LIMITED", 
    "STATE_NORMAL", 
    "STATE_RECEIVED", 
    "_initialize", 
    "getCount", 
    "getPackSize", 
    "getState", 
    "getStorageCount", 
    "getType", 
    "setCount", 
    "setPackSize", 
    "setState", 
    "setStorageCount", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getPackSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getStorageCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setPackSize

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setStorageCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_FEATURE", 
    "_MULTIPLE_GIFT_PROCESSOR", 
    "_SINGLE_GIFT_PROCESSOR", 
    "_SelectableRewardManager__isAvailableBonus", 
    "_SelectableRewardManager__itemsCache", 
    "_SelectableRewardManager__offersDataProvider", 
    "_getBonusOffer", 
    "_getBonusOfferToken", 
    "_getFeatureTokens", 
    "_getGiftTokenFromOffer", 
    "_iterAvailableTokens", 
    "_packTokenData", 
    "chooseReward", 
    "chooseRewards", 
    "defaultGiftExtractor", 
    "getAvailableSelectableBonuses", 
    "getBonusOptions", 
    "getBonusReceivedOptions", 
    "getRemainedChoices", 
    "getRemainedChoicesForFeature", 
    "getSelectableBonuses", 
    "getTabTooltipData", 
    "giftBonusesExtractor", 
    "giftRawBonusesExtractor", 
    "isFeatureReward"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._SelectableRewardManager__isAvailableBonus

- Kind: method
- Signature: (cls, condition, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._getBonusOfferToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._getFeatureTokens

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._getGiftTokenFromOffer

- Kind: method
- Signature: (offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._iterAvailableTokens

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._packTokenData

- Kind: method
- Signature: (cls, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.chooseReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.chooseRewards

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.defaultGiftExtractor

- Kind: method
- Signature: (gift, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getAvailableSelectableBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getBonusOptions

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getBonusReceivedOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getRemainedChoices

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getRemainedChoicesForFeature

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getSelectableBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.giftBonusesExtractor

- Kind: method
- Signature: (gift, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.giftRawBonusesExtractor

- Kind: method
- Signature: (gift, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getLimit", 
    "getType", 
    "setCount", 
    "setLimit", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.getLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.setLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel"
}

### gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SelectedRewardsTooltipView__cart", 
    "_SelectedRewardsTooltipView__count", 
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

### gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView"
}

### gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl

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

### gui.impl.lobby.common.selectable_reward_base.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewImpl"
}

### gui.impl.lobby.common.selectable_reward_base.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.lobby.common.selectable_reward_base.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewSettings"
}

### gui.impl.lobby.common.selectable_reward_base.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewSettings"
}

### gui.impl.lobby.common.selectable_reward_base.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewSettings"
}

### gui.impl.lobby.common.selectable_reward_base.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewSettings"
}

### gui.impl.lobby.common.selectable_reward_base.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewSettings"
}

### gui.impl.lobby.common.selectable_reward_base.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.selectable_reward_base.ViewSettings"
}

### gui.impl.lobby.common.selectable_reward_base.getDefaultBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.selectable_reward_base.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.selectable_reward_base.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.selectable_reward_base.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.selectable_reward_base.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.selectable_reward_base.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel.getSelectableRewardModelType (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel — DECLARES_PROPERTY → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel.selectableRewardModel (Runtime property descriptor)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__addItemToOrder (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__checkTabLimit (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__createReward (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__fillRewards (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__fillTabs (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__getName (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__getTotalCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__getTotalTabCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__prepareRewardsData (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__processRewards (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__processTabs (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__selectTab (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateReward (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateRewardViewModel (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateRewardsState (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateTabViewModel (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._SelectableRewardBase__updateTotalCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._finalize (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getCart (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getItemsSortKey (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getReceivedRewards (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getRewardType (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getRewardsInCartCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getTabs (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._getTypesSortKey (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._initialize (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._iterSelectableBonus (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._makeOrder (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onCloseClick (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onOkClick (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onRewardAdd (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onRewardReduce (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._onTabClick (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._processReceivedRewards (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._setCart (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._setTabs (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._sortCart (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase._sortContent (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — DECLARES_PROPERTY → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getPackSize (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getState (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getStorageCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.getType (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setPackSize (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setState (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setStorageCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel.setType (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._SelectableRewardManager__isAvailableBonus (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._getBonusOffer (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._getBonusOfferToken (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._getFeatureTokens (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._getGiftTokenFromOffer (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._iterAvailableTokens (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager._packTokenData (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.chooseReward (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.chooseRewards (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.defaultGiftExtractor (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getAvailableSelectableBonuses (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getBonusOptions (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getBonusReceivedOptions (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getRemainedChoices (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getRemainedChoicesForFeature (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getSelectableBonuses (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.giftBonusesExtractor (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.giftRawBonusesExtractor (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.getCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.getLimit (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.getType (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.setCount (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.setLimit (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel.setType (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectableRewardTabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView — DECLARES_PROPERTY → gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.selectable_reward_base.SelectedRewardsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base.ViewSettings — DECLARES_METHOD → gui.impl.lobby.common.selectable_reward_base.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.common.selectable_reward_base.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.selectable_reward_base.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.common.selectable_reward_base.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.selectable_reward_base.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.common.selectable_reward_base.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.selectable_reward_base.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.common.selectable_reward_base.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.selectable_reward_base.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.common.selectable_reward_base.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.selectable_reward_base.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.common.selectable_reward_base.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.selectable_reward_base — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.common.selectable_reward_base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:19Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 135 relationships.
