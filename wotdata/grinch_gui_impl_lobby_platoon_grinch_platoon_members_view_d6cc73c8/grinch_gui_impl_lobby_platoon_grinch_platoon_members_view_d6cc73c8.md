# grinch.gui.impl.lobby.platoon.grinch_platoon_members_view runtime API

- Module: grinch.gui.impl.lobby.platoon.grinch_platoon_members_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:07Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ChatSubview", 
    "Enum", 
    "GrinchMembersView", 
    "PLAYER_GUI_STATUS", 
    "R", 
    "SlotModel", 
    "SquadMembersView", 
    "_PrebattleTypes", 
    "absolute_import", 
    "backport", 
    "i18n"
  ]
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview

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

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Kind: method
- Signature: (self, channelController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onSend

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_getTitle", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_layoutID", 
    "_onFindPlayers", 
    "_onLoading", 
    "_prebattleType", 
    "_setPlayerData"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._setPlayerData

- Kind: method
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.PLAYER_GUI_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE", 
    "CREATOR", 
    "LOCKED", 
    "NORMAL", 
    "READY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "getErrorType", 
    "getEstimatedTime", 
    "getInfoText", 
    "getIsDisabled", 
    "getIsEmpty", 
    "getIsInBattle", 
    "getIsSearching", 
    "getPlayerType", 
    "getPrebattleType", 
    "getSearchStartTime", 
    "getSlotId", 
    "getSlotLabelElements", 
    "getSlotLabelElementsType", 
    "player", 
    "setErrorType", 
    "setEstimatedTime", 
    "setInfoText", 
    "setIsDisabled", 
    "setIsEmpty", 
    "setIsInBattle", 
    "setIsSearching", 
    "setPrebattleType", 
    "setSearchStartTime", 
    "setSlotId", 
    "setSlotLabelElements"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getErrorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getEstimatedTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getInfoText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsInBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsSearching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getPlayerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSearchStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotLabelElements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotLabelElementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setErrorType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setEstimatedTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setInfoText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsEmpty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsInBattle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsSearching

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setPrebattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSearchStartTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSlotId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSlotLabelElements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 78, 
  "attribute_names": [
    "_SquadMembersView__getActionButtonStateVO", 
    "_SquadMembersView__getClientID", 
    "_SquadMembersView__handleSetPrebattleCoolDown", 
    "_SquadMembersView__onAvailableTiersForSearchChanged", 
    "_SquadMembersView__onFocusChange", 
    "_SquadMembersView__onMinimized", 
    "_SquadMembersView__onPlayerSpeaking", 
    "_SquadMembersView__onServerSettingsChange", 
    "_SquadMembersView__onStatusChangedContextMenu", 
    "_SquadMembersView__onUserActionReceived", 
    "_SquadMembersView__onUsersReceived", 
    "_SquadMembersView__setPreBattleCarouselFocus", 
    "_SquadMembersView__setPreBattleCarouselOpened", 
    "_SquadMembersView__updateVoiceChatToggleState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviewToLayout", 
    "_addSubviews", 
    "_convertSlotLabelData", 
    "_createPremiumBonusModel", 
    "_createXpBonusModel", 
    "_eventsCache", 
    "_finalize", 
    "_getActionButtonStateInfo", 
    "_getEstimatedTimeInQueue", 
    "_getIsVehiclePremium", 
    "_getLayoutStyle", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowData", 
    "_initWindowModeSpecificData", 
    "_initialize", 
    "_isCommander", 
    "_itemsCache", 
    "_layoutID", 
    "_lobbyContext", 
    "_onFindPlayers", 
    "_onHidden", 
    "_onInviteFriends", 
    "_onLeavePlatoon", 
    "_onLoading", 
    "_onShown", 
    "_onSwitchReady", 
    "_onToggleMuteAll", 
    "_platoonCtrl", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_setHeaderBg", 
    "_setModeSlotSpecificData", 
    "_setNoBonusInformation", 
    "_setPlayerData", 
    "_setVehicleData", 
    "_slotModelClass", 
    "_updateButtons", 
    "_updateFindPlayersButton", 
    "_updateHeader", 
    "_updateMembers", 
    "_updateReadyButton", 
    "_viewModelClass", 
    "bwProto", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "getPrebattleType", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Kind: method
- Signature: (self, windowStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Kind: method
- Signature: (self, isFocusIn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Kind: method
- Signature: (self, isWindowOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addSubviewToLayout

- Kind: method
- Signature: (self, subview)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._convertSlotLabelData

- Kind: method
- Signature: (slotLabelArray, slotLabelHtml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._createPremiumBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._createXpBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initWindowData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onInviteFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onLeavePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onSwitchReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onToggleMuteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setBonusInformation

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setPlayerData

- Kind: method
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setVehicleData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateReadyButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView"
}

### grinch.gui.impl.lobby.platoon.grinch_platoon_members_view._PrebattleTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — DECLARES_PROPERTY → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.ChatSubview — INHERITS → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum._convert (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._addSubviews (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._getTitle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._onFindPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView._setPlayerData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.GrinchMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.PLAYER_GUI_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getErrorType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getEstimatedTime (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getInfoText (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsDisabled (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsEmpty (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsInBattle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getIsSearching (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getPlayerType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getPrebattleType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSearchStartTime (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotId (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotLabelElements (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.getSlotLabelElementsType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setErrorType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setEstimatedTime (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setInfoText (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsDisabled (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsEmpty (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsInBattle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setIsSearching (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setPrebattleType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSearchStartTime (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSlotId (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.setSlotLabelElements (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — DECLARES_PROPERTY → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel.player (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_METHOD → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_PROPERTY → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_PROPERTY → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — DECLARES_PROPERTY → grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view.SquadMembersView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view._PrebattleTypes — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.impl.lobby.platoon.grinch_platoon_members_view — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:07Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 121 relationships.
