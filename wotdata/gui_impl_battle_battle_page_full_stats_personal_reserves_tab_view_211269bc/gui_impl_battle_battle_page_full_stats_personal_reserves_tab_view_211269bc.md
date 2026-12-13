# gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view runtime API

- Module: gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:31Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BigWorld", 
    "IBoostersStateProvider", 
    "Notifiable", 
    "PERSONAL_RESOURCE_ORDER", 
    "PeriodicNotifier", 
    "PersonalReservesTabView", 
    "PersonalReservesTabViewModel", 
    "R", 
    "REQ_CRITERIA", 
    "TabAlias", 
    "TabsAliases", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "addEventGroup", 
    "addPersonalBoostersGroup", 
    "args2params", 
    "dependency", 
    "generatePersonalReserveTick", 
    "getPersonalBoosterModelDataByResourceType", 
    "logging", 
    "typing"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "personalGoodies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PeriodicNotifier"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_boostersStateProvider", 
    "_finalize", 
    "_getEvents", 
    "_notificatorManager", 
    "_onLoading", 
    "_timeTillNextPersonalReserveTick", 
    "_update", 
    "activatePersonalReserve", 
    "createToolTipContent", 
    "fillViewModel", 
    "handleTabChange", 
    "onBoosterActivate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._timeTillNextPersonalReserveTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.activatePersonalReserve

- Kind: method
- Signature: (self, boosterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.handleTabChange

- Kind: method
- Signature: (self, tabAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.onBoosterActivate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getReserveGroups", 
    "getReserveGroupsType", 
    "getTabSelection", 
    "onBoosterActivate", 
    "setReserveGroups", 
    "setTabSelection"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.getReserveGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.getReserveGroupsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.getTabSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.setReserveGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.setTabSelection

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.TabAlias

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "RESERVES", 
    "STATS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.TabsAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTERS", 
    "QUESTS_PROGRESS", 
    "STATS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewFlags"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl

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

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings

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

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view._logger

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

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.addEventGroup

- Kind: function
- Signature: (groupArray, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.addPersonalBoostersGroup

- Kind: function
- Signature: (resourceType, boosterModelDataByType, groupArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.generatePersonalReserveTick

- Kind: function
- Signature: (boosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.getPersonalBoosterModelDataByResourceType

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

- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.IBoostersStateProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PeriodicNotifier — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.getReserveGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.getReserveGroupsType (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.getTabSelection (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.setReserveGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel.setTabSelection (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._getEvents (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._timeTillNextPersonalReserveTick (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView._update (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.activatePersonalReserve (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.fillViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.handleTabChange (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.onBoosterActivate (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — DECLARES_PROPERTY → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.PersonalReservesTabView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.TabAlias — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.TabsAliases — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewFlags — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getArray (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getBool (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getMap (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getReal (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getResource (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getString (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getValue (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getView (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setArray (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setBool (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setMap (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setReal (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setResource (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setString (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setValue (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setView (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel.commit (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel.hold (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel.rollback (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel.transaction (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings — DECLARES_METHOD → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.battle_page.full_stats.personal_reserves_tab_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:31Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 116 relationships.
