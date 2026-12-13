# gui.impl.lobby.lootbox_system.base.auto_open_view runtime API

- Module: gui.impl.lobby.lootbox_system.base.auto_open_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:15Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.auto_open_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AutoOpenView", 
    "AutoOpenViewModel", 
    "AutoOpenWindow", 
    "IGoodiesCache", 
    "LOOTBOX_COMPENSATION_TOKEN_PREFIX", 
    "LOOTBOX_TOKEN_PREFIX", 
    "R", 
    "REWARDS_GROUP_NAME_RES", 
    "RewardsGroup", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "getGoodiesFilter", 
    "getItemsFilter", 
    "getTankmenFilter", 
    "getVehiclesFilter", 
    "isBattleBooster", 
    "isCrewBook", 
    "isOptionalDevice", 
    "noCompensation", 
    "packBonusGroups", 
    "showItemPreview"
  ]
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_AutoOpenView__filterRewards", 
    "_AutoOpenView__getGroupsLayout", 
    "_AutoOpenView__goodiesCache", 
    "_AutoOpenView__onClose", 
    "_AutoOpenView__showPreview", 
    "_AutoOpenView__updateRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__filterRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__getGroupsLayout

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__showPreview

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__updateRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getBoxesQuantity", 
    "getEventName", 
    "getRewardRows", 
    "getRewardRowsType", 
    "onClose", 
    "onPreview", 
    "setBoxesQuantity", 
    "setEventName", 
    "setRewardRows"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getBoxesQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getRewardRows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getRewardRowsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setBoxesQuantity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setEventName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setRewardRows

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenWindow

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

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.LOOTBOX_COMPENSATION_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RewardsGroup(name, bonusTypes, bonuses, filterFuncs)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusTypes", 
    "bonuses", 
    "filterFuncs", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RewardsGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RewardsGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.bonusTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.filterFuncs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl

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

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings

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

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowFlags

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

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl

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

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.createTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.getGoodiesFilter

- Kind: function
- Signature: (conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.getItemsFilter

- Kind: function
- Signature: (conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.getTankmenFilter

- Kind: function
- Signature: (tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.getVehiclesFilter

- Kind: function
- Signature: (conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.isBattleBooster

- Kind: function
- Signature: (itemTypeID, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.isCrewBook

- Kind: function
- Signature: (itemTypeID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.isOptionalDevice

- Kind: function
- Signature: (itemTypeID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.noCompensation

- Kind: function
- Signature: (info, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.packBonusGroups

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.auto_open_view.showItemPreview

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getBoxesQuantity (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getRewardRows (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.getRewardRowsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setBoxesQuantity (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel.setRewardRows (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__filterRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__getGroupsLayout (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__onClose (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__showPreview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._AutoOpenView__updateRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.AutoOpenWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._asdict (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._make (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup._replace (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.bonusTypes (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.bonuses (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.filterFuncs (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup.name (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.RewardsGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.auto_open_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.auto_open_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:23Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 81 relationships.
