# gui.impl.lobby.platoon.view.subview.platoon_chat_subview runtime API

- Module: gui.impl.lobby.platoon.view.subview.platoon_chat_subview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:38Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ChatMessageModel", 
    "ChatModel", 
    "ChatSubview", 
    "GFChannelViewInterface", 
    "IAnonymizerController", 
    "IPlatoonController", 
    "LobbyMessageBuilder", 
    "R", 
    "TimeFormatter", 
    "ViewImpl", 
    "ViewSettings", 
    "_R_SQUAD", 
    "_logger", 
    "backport", 
    "dependency", 
    "g_settings", 
    "logging", 
    "typing"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getKey", 
    "getPlayerNameType", 
    "getTextType", 
    "getTimeStampType", 
    "playerName", 
    "setKey", 
    "text", 
    "timeStamp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getPlayerNameType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getTextType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getTimeStampType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.playerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.setKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.timeStamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getCanClearInput", 
    "getHeaderExtraInfoType", 
    "getMessages", 
    "getMessagesType", 
    "headerExtraInfo", 
    "onInputCleared", 
    "onSend", 
    "setCanClearInput", 
    "setMessages"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getCanClearInput

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getHeaderExtraInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getMessagesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.headerExtraInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.setCanClearInput

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.setMessages

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_ChatSubview__addListeners", 
    "_ChatSubview__addMessage", 
    "_ChatSubview__anonymizerController", 
    "_ChatSubview__clearMessages", 
    "_ChatSubview__onAnonymizerStateChanged", 
    "_ChatSubview__onChannelControllerChanged", 
    "_ChatSubview__onInputCleared", 
    "_ChatSubview__onSend", 
    "_ChatSubview__platoonCtrl", 
    "_ChatSubview__removeListeners", 
    "_ChatSubview__updateHeaderText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "addMessageToView", 
    "onChannelControllerInited", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__clearMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onChannelControllerChanged

- Kind: method
- Signature: (self, channelController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onInputCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onSend

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__updateHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addMessageToView", 
    "onChannelControllerInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.setAnonymized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "build", 
    "getGroup", 
    "getGuiType", 
    "lobbyContext", 
    "setGroup", 
    "setGuiType", 
    "setName", 
    "setText", 
    "setTime", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setGroup

- Kind: method
- Signature: (self, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setGuiType

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setTime

- Kind: method
- Signature: (self, time_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl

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

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings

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

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings"
}

### gui.impl.lobby.platoon.view.subview.platoon_chat_subview._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getKey (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getPlayerNameType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getTextType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.getTimeStampType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.setKey (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.playerName (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.text (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel.timeStamp (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatMessageModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getCanClearInput (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getHeaderExtraInfoType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getMessages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.getMessagesType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.setCanClearInput (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.setMessages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel.headerExtraInfo (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.addMessageToView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ChatSubview — INHERITS → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface.addMessageToView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface.onChannelControllerInited (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.GFChannelViewInterface — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IAnonymizerController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.build (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.getGroup (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.getGuiType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setGroup (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setGuiType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder.setTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.LobbyMessageBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings — DECLARES_METHOD → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_chat_subview — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:48Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 145 relationships.
