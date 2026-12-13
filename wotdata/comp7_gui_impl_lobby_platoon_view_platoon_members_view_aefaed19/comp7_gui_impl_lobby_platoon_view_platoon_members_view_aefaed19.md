# comp7.gui.impl.lobby.platoon.view.platoon_members_view runtime API

- Module: comp7.gui.impl.lobby.platoon.view.platoon_members_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:54Z
- Symbols: 269
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.platoon.view.platoon_members_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "CLIENT_UNIT_CMD", 
    "ChatSubview", 
    "Comp7MembersView", 
    "Comp7SlotModel", 
    "Comp7WindowModel", 
    "Division", 
    "DivisionTooltip", 
    "DropdownItem", 
    "ErrorType", 
    "FifthRankTooltip", 
    "GeneralRankTooltip", 
    "IComp7Controller", 
    "ILobbyContext", 
    "PrebattleTypes", 
    "ProgressionItemBaseModel", 
    "R", 
    "Rank", 
    "RankCompatibilityTooltip", 
    "SELECTOR_BATTLE_TYPES", 
    "SeasonName", 
    "SixthRankTooltip", 
    "SquadBonusTooltipContent", 
    "SquadMembersView", 
    "_LayoutStyle", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "backport", 
    "comp7_shared", 
    "dependency", 
    "findFirst", 
    "g_eventDispatcher", 
    "getPlatoonBonusState", 
    "getSeasonNameEnum", 
    "logging", 
    "lrange", 
    "prbEntityProperty", 
    "prb_getters", 
    "setRankItemData", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SET_SQUAD_SIZE", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview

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

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Kind: method
- Signature: (self, channelController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_Comp7MembersView__getDivision", 
    "_Comp7MembersView__getDropDownItemTooltipText", 
    "_Comp7MembersView__getDropDownTooltipText", 
    "_Comp7MembersView__lobbyCtx", 
    "_Comp7MembersView__onMemberCountDropdown", 
    "_Comp7MembersView__updateDropDown", 
    "_Comp7MembersView__updateDropdownItem", 
    "_Comp7MembersView__updateEntityState", 
    "_Comp7MembersView__updateMemberCountDropdown", 
    "_Comp7MembersView__updateRankTips", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviews", 
    "_comp7Controller", 
    "_getLayoutStyle", 
    "_hasFreeSlot", 
    "_initWindowModeSpecificData", 
    "_layoutID", 
    "_onLoading", 
    "_prebattleType", 
    "_removeListeners", 
    "_setModeSlotSpecificData", 
    "_slotModelClass", 
    "_updateHeader", 
    "_viewModelClass", 
    "createToolTipContent", 
    "prbEntity"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__getDivision

- Kind: method
- Signature: (cls, rank, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__getDropDownItemTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__getDropDownTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__onMemberCountDropdown

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateDropDown

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateDropdownItem

- Kind: method
- Signature: (self, item, playersCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateEntityState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateMemberCountDropdown

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateRankTips

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsWaiting", 
    "getRankDataType", 
    "rankData", 
    "setIsWaiting"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.slot_model.SlotModel"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel.getIsWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel.getRankDataType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel.rankData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel.setIsWaiting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getHeaderType", 
    "getRankLimits", 
    "getRankLimitsType", 
    "getSeasonName", 
    "getSlots", 
    "getSlotsType", 
    "getTopPercentage", 
    "getTopPlayerType", 
    "header", 
    "setRankLimits", 
    "setSeasonName", 
    "setSlots", 
    "setTopPercentage", 
    "topPlayer"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getHeaderType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getRankLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getRankLimitsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getSeasonName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getTopPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getTopPlayerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.header

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.setRankLimits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.setSeasonName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.setTopPercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.topPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Division

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "D", 
    "E", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DivisionTooltip__params", 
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

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getMetaType", 
    "meta"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.gf_drop_down_item.GfDropDownItem"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.getMetaType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.meta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "MODEOFFLINE", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_FifthRankTooltip__comp7Controller", 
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

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_GeneralRankTooltip__params", 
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

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLEROYAL", 
    "COMP7", 
    "COMP7LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUNRANDOM", 
    "MAPBOX", 
    "SQUAD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getDivisions", 
    "getDivisionsType", 
    "getFrom", 
    "getRank", 
    "getTo", 
    "setDivisions", 
    "setFrom", 
    "setRank", 
    "setTo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getDivisionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.setDivisions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.setFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.setTo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RankCompatibilityTooltip__comp7Controller", 
    "_RankCompatibilityTooltip__rankRangeRestriction", 
    "_RankCompatibilityTooltip__squadSize", 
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

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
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

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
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

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView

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

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Kind: method
- Signature: (self, windowStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Kind: method
- Signature: (self, isFocusIn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Kind: method
- Signature: (self, isWindowOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout

- Kind: method
- Signature: (self, subview)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData

- Kind: method
- Signature: (slotLabelArray, slotLabelHtml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData

- Kind: method
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HORIZONTAL", 
    "HORIZONTAL_SHORT", 
    "VERTICAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.getPlatoonBonusState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.getSeasonNameEnum

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### comp7.gui.impl.lobby.platoon.view.platoon_members_view.setRankItemData

- Kind: function
- Signature: (itemModel, rankIdx, ranksConfig)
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

- comp7.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — INHERITS → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__getDivision (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__getDropDownItemTooltipText (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__getDropDownTooltipText (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__onMemberCountDropdown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateDropDown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateDropdownItem (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateEntityState (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateMemberCountDropdown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._Comp7MembersView__updateRankTips (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._addSubviews (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._getLayoutStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._hasFreeSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._initWindowModeSpecificData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._setModeSlotSpecificData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._updateHeader (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._slotModelClass (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView._viewModelClass (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView.prbEntity (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7MembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel.getIsWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel.getRankDataType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel.setIsWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel.rankData (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7SlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.platoon.slot_model.SlotModel (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getHeaderType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getRankLimits (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getRankLimitsType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getSlots (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getSlotsType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.getTopPlayerType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.setRankLimits (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.setSlots (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.header (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel.topPlayer (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Comp7WindowModel — INHERITS → gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.DivisionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Division — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.getMetaType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.meta (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem — INHERITS → gui.impl.gen.view_models.ui_kit.gf_drop_down_item.GfDropDownItem (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.FifthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.GeneralRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getDivisions (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getDivisionsType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.getTo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.setDivisions (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.setFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel.setTo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.ProgressionItemBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.RankCompatibilityTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.Rank — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SixthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:05Z | runtime_introspection | Read-only REPL inventory: 269 symbols and 273 relationships.
- 2026-12-13T12:15:54Z | runtime_introspection | Read-only REPL inventory: 269 symbols and 273 relationships.
