# holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip runtime API

- Module: holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:12Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BestFriendsDataKeys", 
    "HoFriendsTooltipModel", 
    "IFriendServiceController", 
    "NyFriendsTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.BestFriendsDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IS_REMOVED", 
    "RESOURCES_COOLDOWN", 
    "SPA_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCooldown", 
    "getPayload", 
    "getType", 
    "setCooldown", 
    "setPayload", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setCooldown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setPayload

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_NyFriendsTooltip__cooldown", 
    "_NyFriendsTooltip__friendsService", 
    "_NyFriendsTooltip__getCooldown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._NyFriendsTooltip__cooldown

- Kind: method
- Signature: (timeTill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._NyFriendsTooltip__getCooldown

- Kind: method
- Signature: (self, friendId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl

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

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings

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

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.BestFriendsDataKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getPayload (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setPayload (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.HoFriendsTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._NyFriendsTooltip__cooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._NyFriendsTooltip__getCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.NyFriendsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ny_friends_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:12Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 61 relationships.
